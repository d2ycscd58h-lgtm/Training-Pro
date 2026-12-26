// Orthografischer Rasterer: Tiefe, Teilnummer, Normale je Bildpunkt
#include <math.h>
#include <stdint.h>
void ras(const float*v,const float*n,const int32_t*f,long nf,int id,int W,int H,float*Z,int32_t*I,float*N){
 for(long i=0;i<nf;i++){const int32_t*t=f+3*i;const float*a=v+3*t[0],*b=v+3*t[1],*c=v+3*t[2];
  float A=(b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0]);if(fabsf(A)<1e-9f)continue;
  int x0=ceilf(fminf(a[0],fminf(b[0],c[0]))),x1=floorf(fmaxf(a[0],fmaxf(b[0],c[0]))),y0=ceilf(fminf(a[1],fminf(b[1],c[1]))),y1=floorf(fmaxf(a[1],fmaxf(b[1],c[1])));
  if(x0<0)x0=0;if(y0<0)y0=0;if(x1>=W)x1=W-1;if(y1>=H)y1=H-1;
  for(int y=y0;y<=y1;y++)for(int x=x0;x<=x1;x++){
   float w1=((x-a[0])*(c[1]-a[1])-(y-a[1])*(c[0]-a[0]))/A,w2=((b[0]-a[0])*(y-a[1])-(b[1]-a[1])*(x-a[0]))/A,w0=1-w1-w2;
   if(w0<-1e-4f||w1<-1e-4f||w2<-1e-4f)continue;float z=w0*a[2]+w1*b[2]+w2*c[2];long p=(long)y*W+x;
   if(z>Z[p]){Z[p]=z;I[p]=id;for(int k=0;k<3;k++)N[3*p+k]=w0*n[3*t[0]+k]+w1*n[3*t[1]+k]+w2*n[3*t[2]+k];}}}}
