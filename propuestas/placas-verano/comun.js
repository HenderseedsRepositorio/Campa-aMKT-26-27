// Dibujos compartidos de las propuestas (SVG a mano alzada).
const NS='http://www.w3.org/2000/svg';
function svgEl(s,t,a){const e=document.createElementNS(NS,t);for(const k in a)e.setAttribute(k,a[k]);s.appendChild(e);return e}
// Etapas del maíz. opts: {color, hoja, destacar, tinta, raiz, xs, base, esc}
function dibujarMaiz(s,o){
  const et=o.etapas||[['VE',1],['V2',2],['V4',4],['V6',6],['V8',8]];
  et.forEach(([n,h],i)=>{
    const x=o.x0+i*o.dx, base=o.base, alto=(o.a0||50)+h*(o.ah||40);
    const on=n===o.destacar;
    if(on&&o.marco) o.marco(s,x,base,alto);
    svgEl(s,'path',{d:`M${x} ${base} C ${x-3} ${base-alto*.5}, ${x+3} ${base-alto*.7}, ${x} ${base-alto}`,stroke:on?o.hojaOn:o.hoja,'stroke-width':o.tallo||8,fill:'none','stroke-linecap':'round'});
    for(let k=0;k<h;k++){const y=base-10-k*(alto-18)/Math.max(h,1);const dir=k%2?1:-1;const L=(o.L0||44)+Math.min(k,5)*(o.Lk||10);
      svgEl(s,'path',{d:`M${x} ${y} Q ${x+dir*L*.55} ${y-30} ${x+dir*L} ${y-4}`,stroke:on?o.hojaOn:o.hoja,'stroke-width':o.ancho||9,fill:'none','stroke-linecap':'round',opacity:on?1:(o.op||1)});}
    if(o.etiq){const t=svgEl(s,'text',{x,y:base+o.etiq.dy,'text-anchor':'middle','font-family':o.etiq.font,'font-size':o.etiq.size,fill:on?o.etiq.on:o.etiq.off});t.textContent=n;}
  });
}
const ICONO_DM='<svg viewBox="0 0 24 24" width="1em" height="1em" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"><path d="M22 3 2 10.5l7.5 3L13 21z"/><path d="m22 3-12.5 10.5"/></svg>';
const ICONO_WA='<svg viewBox="0 0 32 32" width="1em" height="1em"><path fill="#25D366" d="M16 3a13 13 0 0 0-11.2 19.6L3 29l6.6-1.7A13 13 0 1 0 16 3z"/><path fill="#fff" d="M11.6 9.3c-.3-.6-.6-.6-.9-.6h-.8c-.3 0-.7.1-1.1.5s-1.4 1.4-1.4 3.4 1.5 4 1.7 4.2 2.9 4.6 7.1 6.3c3.5 1.4 4.2 1.1 5 1s2.4-1 2.8-2 .3-1.8.2-2-.4-.3-.8-.5-2.4-1.2-2.7-1.3-.6-.2-.9.2-1 1.3-1.3 1.6-.5.3-.9.1a10.6 10.6 0 0 1-5.3-4.6c-.4-.7.4-.6 1.1-2.1.1-.3.1-.5 0-.7s-.9-2.2-1.2-3z"/></svg>';
document.querySelectorAll('[data-ico=dm]').forEach(e=>e.insertAdjacentHTML('afterbegin',ICONO_DM));
document.querySelectorAll('[data-ico=wa]').forEach(e=>e.insertAdjacentHTML('afterbegin',ICONO_WA));
