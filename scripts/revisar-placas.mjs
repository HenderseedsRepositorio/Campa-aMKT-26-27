#!/usr/bin/env node
/**
 * Control de calidad de las placas de la línea "Dos tintas".
 *
 *   npm run revisar -- verano-15
 *
 * Avisa por slide: letra por debajo de 34 px (26 en fuentes citadas), contraste
 * bajo contra el papel y más de 40 palabras (una lista de humor o un formulario
 * declara su propio tope con data-palabras="80" en el .slide). No reemplaza mirar la placa: el
 * contraste sobre ilustraciones y el texto pisado se controlan a ojo.
 */
import { readdir, readFile } from 'node:fs/promises';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { chromium } from 'playwright';

const DIR = path.join(path.dirname(fileURLToPath(import.meta.url)), '..', 'docs', 'placas');
const filtro = process.argv[2] || '';
const MAX_PALABRAS = 40;

const archivos = [];
for (const f of (await readdir(DIR)).filter((n) => n.endsWith('.html') && n.includes(filtro)).sort()) {
  if ((await readFile(path.join(DIR, f), 'utf8')).includes('dos-tintas.css')) archivos.push(f);
}
if (!archivos.length) {
  console.log(`Ninguna placa de la línea "Dos tintas" coincide con "${filtro}".`);
  process.exit(1);
}

const navegador = await chromium.launch(
  process.env.CHROMIUM_PATH ? { executablePath: process.env.CHROMIUM_PATH } : {},
);
const informes = await Promise.all(archivos.map(async (f) => {
  const p = await navegador.newPage({ viewport: { width: 1160, height: 1430 } });
  await p.goto('file://' + path.join(DIR, f));
  await p.evaluate(() => document.fonts.ready);
  const slides = await p.evaluate((maximo) => {
    const num = (s) => (s.match(/[\d.]+/g) || []).map(Number);
    const luz = (c) => {
      const [r, g, b] = c.map((x) => { const v = x / 255; return v <= 0.03928 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4; });
      return 0.2126 * r + 0.7152 * g + 0.0722 * b;
    };
    return [...document.querySelectorAll('.slide')].map((s) => {
      const avisos = []; let palabras = 0;
      for (const e of s.querySelectorAll('*')) {
        const t = [...e.childNodes].filter((n) => n.nodeType === 3).map((n) => n.textContent.trim()).filter(Boolean).join(' ');
        if (!t || e.closest('script,style')) continue;
        const c = getComputedStyle(e); const svg = e.ownerSVGElement;
        const m = svg ? e.getScreenCTM() : null;
        const px = parseFloat(c.fontSize) * (m ? Math.hypot(m.a, m.b) : 1);
        const cita = !!e.closest('.fuente');
        if (!cita) palabras += t.split(/\s+/).length;
        const corto = `«${t.slice(0, 40)}»`;
        if (px < (cita ? 25.5 : 27.5)) avisos.push(`letra de ${Math.round(px)} px ${corto}`);
        else if (px < 33.5 && !cita && !e.closest('.wa')) avisos.push(`letra de ${Math.round(px)} px ${corto}`);
        if (svg) continue;
        let fondo = null;
        for (let n = e; n && !fondo; n = n.parentElement) {
          const q = num(getComputedStyle(n).backgroundColor);
          if (q.length === 3 || q[3] > 0.9) fondo = q;
        }
        if (!fondo) continue;
        const a = luz(num(c.color).slice(0, 3)); const b = luz(fondo.slice(0, 3));
        const k = (Math.max(a, b) + 0.05) / (Math.min(a, b) + 0.05);
        if (k < (px >= 60 ? 3 : 4.5)) avisos.push(`contraste ${k.toFixed(1)} ${corto}`);
      }
      const tope = Number(s.dataset.palabras) || maximo;
      if (palabras > tope) avisos.push(`${palabras} palabras (máximo ${tope})`);
      return { palabras, avisos };
    });
  }, MAX_PALABRAS);
  await p.close();
  return { f, slides };
}));
await navegador.close();

let total = 0;
for (const { f, slides } of informes) {
  console.log(`\n${f}`);
  slides.forEach((s, i) => {
    total += s.avisos.length;
    console.log(`  ${i + 1}. ${s.avisos.length ? '✗ ' + s.avisos.join(' · ') : `✓ ${s.palabras} palabras`}`);
  });
}
console.log(`\n${total ? `${total} aviso(s): corregir o justificar.` : 'Sin avisos.'} Falta mirarlas a 375 px de ancho.`);
