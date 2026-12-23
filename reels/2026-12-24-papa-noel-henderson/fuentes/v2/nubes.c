// marcha de rayos sobre nubes volumetricas. uso: nubes params.txt  (una linea por cuadro)
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#include <omp.h>
#define NB 128
#define ND 64
typedef float f;
static f *B,*D;
static inline f cl(f x,f a,f b){return x<a?a:x>b?b:x;}
static inline f mixf(f a,f b,f t){return a+(b-a)*t;}
static inline f ss(f a,f b,f x){x=cl((x-a)/(b-a),0,1);return x*x*(3-2*x);}
static inline f remap(f x,f a,f b,f c,f d){return c+(x-a)/(b-a)*(d-c);}
static unsigned H(int x,int y,int z,int s){unsigned h=x*374761393u+y*668265263u+z*2147483647u+s*1274126177u;h=(h^(h>>13))*1274126177u;h^=h>>16;h*=2246822519u;return h^(h>>13);}
static f R(int x,int y,int z,int s){return (H(x,y,z,s)&0xffffff)/16777216.f;}
static f perlin(f x,f y,f z,int P,int s){int i=floorf(x),j=floorf(y),k=floorf(z);x-=i;y-=j;z-=k;f u=x*x*x*(x*(x*6-15)+10),v=y*y*y*(y*(y*6-15)+10),w=z*z*z*(z*(z*6-15)+10),r=0;for(int a=0;a<2;a++)for(int b=0;b<2;b++)for(int c=0;c<2;c++){int X=((i+a)%P+P)%P,Y=((j+b)%P+P)%P,Z=((k+c)%P+P)%P;f gx=R(X,Y,Z,s)*2-1,gy=R(X,Y,Z,s+7)*2-1,gz=R(X,Y,Z,s+13)*2-1;f n=gx*(x-a)+gy*(y-b)+gz*(z-c);r+=n*(a?u:1-u)*(b?v:1-v)*(c?w:1-w);}return r;}
static f worley(f x,f y,f z,int P,int s){int i=floorf(x),j=floorf(y),k=floorf(z);f m=9;for(int a=-1;a<2;a++)for(int b=-1;b<2;b++)for(int c=-1;c<2;c++){int X=((i+a)%P+P)%P,Y=((j+b)%P+P)%P,Z=((k+c)%P+P)%P;f dx=i+a+R(X,Y,Z,s)-x,dy=j+b+R(X,Y,Z,s+7)-y,dz=k+c+R(X,Y,Z,s+13)-z;f d=dx*dx+dy*dy+dz*dz;if(d<m)m=d;}return 1-cl(sqrtf(m),0,1);}
static void gen(const char*dir){char p[512];sprintf(p,"%s/ruido.bin",dir);B=malloc(NB*NB*NB*4);D=malloc(ND*ND*ND*4);FILE*q=fopen(p,"rb");if(q){fread(B,4,NB*NB*NB,q);fread(D,4,ND*ND*ND,q);fclose(q);return;}
#pragma omp parallel for schedule(dynamic)
for(int k=0;k<NB;k++)for(int j=0;j<NB;j++)for(int i=0;i<NB;i++){f x=(f)i/NB,y=(f)j/NB,z=(f)k/NB,pf=0,a=.5;int P=4;for(int o=0;o<5;o++){pf+=a*perlin(x*P,y*P,z*P,P,o*31);a*=.5;P*=2;}pf=cl(pf*1.25+.5,0,1);f w=.625f*worley(x*4,y*4,z*4,4,101)+.25f*worley(x*8,y*8,z*8,8,202)+.125f*worley(x*16,y*16,z*16,16,303);B[(k*NB+j)*NB+i]=cl(remap(pf,0,1,w,1)*.55f+w*.45f,0,1);}
#pragma omp parallel for schedule(dynamic)
for(int k=0;k<ND;k++)for(int j=0;j<ND;j++)for(int i=0;i<ND;i++){f x=(f)i/ND,y=(f)j/ND,z=(f)k/ND;D[(k*ND+j)*ND+i]=.6f*worley(x*4,y*4,z*4,4,404)+.27f*worley(x*8,y*8,z*8,8,505)+.13f*worley(x*16,y*16,z*16,16,606);}
q=fopen(p,"wb");fwrite(B,4,NB*NB*NB,q);fwrite(D,4,ND*ND*ND,q);fclose(q);}
static inline f tx(const f*T,int N,f x,f y,f z){x-=floorf(x);y-=floorf(y);z-=floorf(z);x*=N;y*=N;z*=N;int i=x,j=y,k=z;f u=x-i,v=y-j,w=z-k;i&=N-1;j&=N-1;k&=N-1;int i1=(i+1)&(N-1),j1=(j+1)&(N-1),k1=(k+1)&(N-1);
const f*a=T+(k*N+j)*N,*b=T+(k*N+j1)*N,*c=T+(k1*N+j)*N,*d=T+(k1*N+j1)*N;f p=mixf(mixf(a[i],a[i1],u),mixf(b[i],b[i1],u),v),q=mixf(mixf(c[i],c[i1],u),mixf(d[i],d[i1],u),v);return mixf(p,q,w);}
typedef struct{f zb,zt,cov,sig,Lb,Ld,ero,Lc,var,floorz,hole;}L;   // capa
static L la[4];static int nl;
static inline f dens(const L*l,f x,f y,f z,int det){f h=(z-l->zb)/(l->zt-l->zb);if(h<=0||h>=1)return 0;f c=tx(B,NB,x/l->Lc,y/l->Lc,.37f);c=cl(l->cov+(c-.5f)*l->var,0,1.2f);if(l->hole>0){f r=sqrtf(x*x+y*y);c-=ss(l->hole,l->hole*.55f,r)*1.2f;}if(c<=.02f)return 0;
f top=mixf(.35f,1.f,cl(c,0,1));f g=ss(0,.10f,h)*(1-ss(top*.55f,top,h));f b=tx(B,NB,x/l->Lb,y/l->Lb,z/l->Lb*1.15f);f d=remap(b*g,1-c,1,0,1);if(d<=0)return 0;
if(det){f e=tx(D,ND,x/l->Ld,y/l->Ld,z/l->Ld);e=mixf(1-e,e,cl(h*4,0,1));d=remap(d,e*l->ero,1,0,1);if(d<=0)return 0;}
return cl(d*1.6f,0,1)*l->sig;}
static inline f all(f x,f y,f z,int det,f*hh){f s=0;for(int i=0;i<nl;i++){f d=dens(la+i,x,y,z,det);if(d>0){s+=d;*hh=(z-la[i].zb)/(la[i].zt-la[i].zb);}}return s;}
static inline f hg(f c,f g){f a=1+g*g-2*g*c;return (1-g*g)/(4*3.14159f*a*sqrtf(a));}
int main(int n,char**v){char dir[512];strcpy(dir,v[1]);char*s=strrchr(dir,'/');*s=0;gen(dir);FILE*q=fopen(v[1],"r");char line[8192];
f sd[3],sc[3],at[3],ab[3],hz[3],h2[3];f fog=9000,gain=1,stepk=.03,smin=3,lejos=14000;
while(fgets(line,sizeof line,q)){char op[64];int k;sscanf(line,"%63s%n",op,&k);char*p=line+k;
if(!strcmp(op,"luz")){sscanf(p,"%f %f %f %f %f %f %f %f %f %f %f %f %f %f %f %f %f %f %f",sd,sd+1,sd+2,sc,sc+1,sc+2,at,at+1,at+2,ab,ab+1,ab+2,hz,hz+1,hz+2,&fog,h2,h2+1,h2+2);f m=sqrtf(sd[0]*sd[0]+sd[1]*sd[1]+sd[2]*sd[2]);for(int i=0;i<3;i++)sd[i]/=m;}
else if(!strcmp(op,"paso"))sscanf(p,"%f %f %f",&stepk,&smin,&lejos);
else if(!strcmp(op,"capas0"))nl=0;
else if(!strcmp(op,"capa")){L*l=la+nl++;l->hole=0;sscanf(p,"%f %f %f %f %f %f %f %f %f %f",&l->zb,&l->zt,&l->cov,&l->sig,&l->Lb,&l->Ld,&l->ero,&l->Lc,&l->var,&l->hole);}
else if(!strcmp(op,"cuadro")){int W,Hh;f o[3],r[3],u[3],w[3],th,off[3],ang;char zf[512],of[512];sscanf(p,"%d %d %f %f %f %f %f %f %f %f %f %f %f %f %f %f %f %f %511s %511s",&W,&Hh,o,o+1,o+2,r,r+1,r+2,u,u+1,u+2,w,w+1,w+2,&th,off,off+1,off+2,zf,of);
f*Z=0;if(strcmp(zf,"-")){Z=malloc(W*Hh*4);FILE*z=fopen(zf,"rb");fread(Z,4,W*Hh,z);fclose(z);}
f*O=calloc(W*Hh*8,4);f zlo=1e9,zhi=-1e9;for(int i=0;i<nl;i++){zlo=fminf(zlo,la[i].zb);zhi=fmaxf(zhi,la[i].zt);}
#pragma omp parallel for schedule(dynamic,4)
for(int y=0;y<Hh;y++)for(int x=0;x<W;x++){f sx=((x+.5f)/W*2-1)*th*W/Hh,sy=(1-(y+.5f)/Hh*2)*th,d[3];for(int i=0;i<3;i++)d[i]=w[i]+r[i]*sx+u[i]*sy;f m=sqrtf(d[0]*d[0]+d[1]*d[1]+d[2]*d[2]);for(int i=0;i<3;i++)d[i]/=m;
f oz=o[2]+off[2],t0=0,t1=lejos;if(fabsf(d[2])<1e-5f)d[2]=1e-5f;f a=(zlo-oz)/d[2],b=(zhi-oz)/d[2];if(a>b){f t=a;a=b;b=t;}t0=fmaxf(t0,a);t1=fminf(t1,b);f zs=Z?Z[y*W+x]*m:1e9f;f*q8=O+(y*W+x)*8;q8[3]=q8[7]=1;if(t1<=t0)continue;
f co=d[0]*sd[0]+d[1]*sd[1]+d[2]*sd[2];f hzz[3];{f a2=(d[0]*sd[0]+d[1]*sd[1])/(sqrtf(d[0]*d[0]+d[1]*d[1])*sqrtf(sd[0]*sd[0]+sd[1]*sd[1])+1e-6f)*.5f+.5f;a2=a2*a2;for(int i=0;i<3;i++)hzz[i]=mixf(h2[i],hz[i],a2);}f ph[3];for(int i=0;i<3;i++){f c=powf(.5f,i);ph[i]=mixf(hg(co,.72f*c),hg(co,-.18f*c),.42f);}
f ig=fmodf(52.9829189f*fmodf(.06711056f*x+.00583715f*y,1.f),1.f);f t=t0,st=fmaxf(smin,stepk*t);t+=st*ig;f T=1,C[3]={0,0,0};int seg=(zs<1e8f)?0:1;int empty=0;if(seg==1)q8[3]=1;
while(t<t1&&T>.004f){if(seg==0&&t>zs){for(int i=0;i<3;i++)q8[i]=C[i],C[i]=0;q8[3]=T;T=1;seg=1;}
f X=o[0]+off[0]+d[0]*t,Y=o[1]+off[1]+d[1]*t,Zz=oz+d[2]*t,h=0;st=fmaxf(smin,stepk*t);f de=all(X,Y,Zz,t<4500,&h);if(de>0){f tau=0,ls=fmaxf(9,smin*2.2f),lt=0;for(int i=0;i<6;i++){lt+=ls;f hh=0;tau+=all(X+sd[0]*lt,Y+sd[1]*lt,Zz+sd[2]*lt,i<2&&t<1500,&hh)*ls;ls*=1.9f;if(tau>9)break;}
f sn=0,A=1,Bb=1;for(int i=0;i<3;i++){sn+=A*ph[i]*expf(-tau*Bb);A*=.62f;Bb*=.32f;}sn*=(1-expf(-de*70-.18f))*1.25f;
f hh=0,up=all(X,Y,Zz+35,0,&hh)*45+all(X,Y,Zz+110,0,&hh)*80;f am=expf(-up*.42f);f ta=expf(-de*st);f fg=1-expf(-t/fog);for(int i=0;i<3;i++){f li=sc[i]*sn*9.f+mixf(ab[i],at[i],cl(h*.8f+.2f,0,1))*mixf(.30f,1,am);li=mixf(li,hzz[i],fg);C[i]+=T*li*(1-ta);}T*=ta;empty=0;t+=st;}
else{empty++;t+=empty>3?st*1.7f:st;}}
if(seg==0){for(int i=0;i<3;i++)q8[i]=C[i];q8[3]=T;}else{for(int i=0;i<3;i++)q8[4+i]=C[i];q8[7]=T<.004f?0:T;}}
FILE*g=fopen(of,"wb");fwrite(O,4,W*Hh*8,g);fclose(g);free(O);if(Z)free(Z);printf("ok %s\n",of);fflush(stdout);}}
return 0;}
