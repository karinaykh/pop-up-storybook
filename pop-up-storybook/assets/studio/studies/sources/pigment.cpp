// Deterministic pigment, bristles and cotton paper.
// The painter works in premultiplied, scene-referred sRGB. Paint is matte.
// Brush fibre groups keep their own load from one end of a stroke to the other.
#include <algorithm>
#include <cmath>
#include <cstdint>
#include <vector>
#include <array>
using namespace std;
static inline float sat(float x) {return max(0.f,min(1.f,x));}
static inline float mixf(float a,float b,float u){return a+(b-a)*u;}
static inline float sm(float a) {a=sat(a);return a*a*(3-2*a);}
static inline uint32_t scramble(uint32_t x){x^=x>>16;x*=0x7feb352d;x^=x>>15;x*=0x846ca68b;x^=x>>16;return x;}
static inline float ran(uint32_t k){return (scramble(k)>>8)*(1.f/8388608.f)-1.f;}
static inline float ranxy(int x,int y,uint32_t seed=0){return ran((uint32_t)x*0x5e53a897u+(uint32_t)y*0xba3899b5u+seed);}
static inline float noise(float x,float y,uint32_t s=1581){
 int a=floorf(x),b=floorf(y);float u=sm(x-a),v=sm(y-b);
 return mixf(mixf(ranxy(a,b,s),ranxy(a+1,b,s),u),mixf(ranxy(a,b+1,s),ranxy(a+1,b+1,s),u),v);
}
static inline float hair(float y,uint32_t s){
 int b=floorf(y);return mixf(ran(s+b),ran(s+b+1),sm(y-b));
}
struct Pixel{float r,g,b,a;};
struct Knot{float x,y,w;};
struct Track{float d,u,v;};
static inline Pixel blend(Pixel a,Pixel b,float u){return {mixf(a.r,b.r,u),mixf(a.g,b.g,u),mixf(a.b,b.b,u),mixf(a.a,b.a,u)};}
static inline void coat(Pixel &p,Pixel c,float k,float tint,float hue){
 k=sat(k);p.r+=k*(c.r+tint+hue-p.r);p.g+=k*(c.g+tint-p.g);p.b+=k*(c.b+tint-hue*.85f-p.b);p.a+=k*(1.f-p.a);
}
struct Sheet{
 int W,H;float S;
 vector<Pixel> a;
 vector<float> tooth;
 vector<Track> tab;
 Sheet(int w,int h,float s):W(w),H(h),S(s),a(w*h),tooth(w*h){
  for(int j=0;j<H;j++)for(int i=0;i<W;i++){
   float x=i/S,y=j/S;
   tooth[j*W+i]=.49f*ranxy(i,j,18)+.38f*noise(1.65*x+.42*y,1.27*y-.26*x,245)+.37f*noise(.74*x,.76*y,65)+.22f*noise(x*.26f+y*.07f,y*.36f,4);
  }
 }
 inline Pixel at(float x,float y){
  x=clamp(x,.0f,W-1.01f);y=clamp(y,.0f,H-1.01f);
  int i=int(x),j=int(y),n=j*W+i;
  return blend(blend(a[n],a[n+1],x-i),blend(a[n+W],a[n+W+1],x-i),y-j);
 }
};
extern "C" {
Sheet* create(int W,int H,float s){return new Sheet(W,H,s);}
void release(Sheet* c){delete c;}
void solid(Sheet* c,float r,float g,float b,float a){fill(c->a.begin(),c->a.end(),Pixel{a*r,a*g,a*b,a});}
void stroke(Sheet* c,Knot *p,int N, float R,float G,float B,float strength,float dry,float flat, float variation,uint32_t k){
 if(N<2||strength<=0)return;
 const int W=c->W,H=c->H;const float S=c->S;
 float xl=1e7f,xr=-1e7f,yt=1e7f,yb=-1e7f,mw=0;
 vector<float> z(N,0.f);
 for(int j=0;j<N;j++){
  p[j].x*=S;p[j].y*=S;p[j].w=max(.5f,p[j].w*.5f*S);
  auto [x,y,r]=p[j];r=r*1.22f+1;
  xl=min(xl,x-r);xr=max(xr,x+r);yt=min(yt,y-r);yb=max(yb,y+r);mw=max(mw,p[j].w/S);
  if(j)z[j]=z[j-1]+hypotf(x-p[j-1].x,y-p[j-1].y);
 }
 int l=max(0,(int)floor(xl)),r=min(W,(int)ceil(xr)),t=max(0,(int)floor(yt)),b=min(H,(int)ceil(yb));
 if(r<=l||b<=t||z.back()<.05f)return;
 int w=r-l,nn=(b-t)*w;
 if(c->tab.size()<(size_t)nn)c->tab.resize(nn);
 auto tab=c->tab.data();fill_n(tab,nn,Track{2.f,0.f,0.f});
 for(int j=1;j<N;j++){
  auto [x,y,f]=p[j-1];auto [X,Y,F]=p[j];
  float m=max(f,F)*1.22f+1,dx=X-x,dy=Y-y,v1=dx*dx+dy*dy;
  if(v1<.00001f)continue;
  float il=1.f/sqrtf(v1),is=1.f/v1;
  int L=max(l,int(floorf(min(x,X)-m))),T=max(t,int(floorf(min(y,Y)-m))),D=min(b,int(ceilf(max(y,Y)+m))),U=min(r,int(ceilf(max(x,X)+m)));
  for(int j0=T;j0<D;j0++){
   int a=(j0-t)*w-l;
   float vy=j0+.5f-y;
   for(int i=L;i<U;i++){
    float vx=i+.5f-x,rat=(vx*dx+vy*dy)*is,h=sat(rat),rad=mixf(f,F,h);
    float d1=vx-dx*h,d2=vy-dy*h,dd=(d1*d1+d2*d2)/(rad*rad);
    if(dd>=tab[a+i].d)continue;
    float un=mixf(z[j-1],z[j],h);
    if(j==1&&rat<0)un=rat/il;
    if(j==N-1&&rat>1)un=z.back()+(rat-1.f)/il;
    tab[a+i]={dd,un/S,(vy*dx-vx*dy)*il/rad};
   }
  }
 }
 const float len=z.back()/S;
 float big=sm((mw-1.f)/10.f),soft=min(.48f,.041f+.64f/(mw*S)+.11f*dry), id=k*0.000003f;
 for(int j=t;j<b;j++)for(int i=l;i<r;i++){
  auto [d,u,v]=tab[(j-t)*w+i-l]; if(d>1.42f)continue;
  int j0=j*W+i;
  float tooth=c->tooth[j0],ar=sqrtf(d),ax=v*mw;
  float a1=hair(ax*.33f,k+44), a2=hair(ax*1.17f,k+54),a3=hair(ax*2.68f,k+84);
  float br=a1*.47f+a2*.54f+a3*.51f;
  float smear=noise(u*.061f,ax*.39f,k+8812), laden=noise(u*.028f,ax*.14f,k+321),slow=noise(u*.007f,ax*.068f,k+675);
  float sx=min(u,len-u), end=.45f*(1-sm(sx/(.001f+.52f*mw)));
  float dc=ar +big*(.046f*smear+.034f*laden+.027f*slow+.038f*tooth)*(1+dry);
  float cov=sm((1.f+.45f*soft-dc)/soft);
  if(flat>.002f){
   float fr=.7f*a1+.55f*a2+.31f*a3;
   cov*=mixf(1,sm((sx+.12f*mw+fr*(.04f+.27f*dry)*mw+tooth*.9f)/(.6f+.09f*mw)),flat);
  }
  float load=1.03f-dry*(.76f+ar*ar*.48f+end)+(.15f+.56f*dry)*tooth+.34f*dry*smear+.34f*dry*br+.25f*dry*laden;
  float ink=strength*cov*sm((load+.13f)/.57f);
  float t0=variation*(3.1f*tooth+3.3f*smear+5.6f*laden+5.f*br+4.3f*slow+1.7f*ranxy(i,j,k));
  float t1=variation*(3.2f*slow+1.4f*a1+3.4f*laden);
  coat(c->a[j0],{R,G,B,1},ink,t0,t1);
 }
}
// A polygon is only the scaffold. Paint across its interior with a loosely
// streaked broad brush. The angle names the direction in which it was worked.
void mass(Sheet* c,Knot* p,int N,float R,float G,float B,float strength,float dry,float angle,float variation,uint32_t k){
 const float S=c->S,xx=cosf(angle),yy=sinf(angle);
 float lo=1e6f,hi=-1e6f;
 for(int j=0;j<N;j++){p[j].x*=S;p[j].y*=S;lo=min(lo,p[j].y);hi=max(hi,p[j].y);}
 vector<float> xs;xs.reserve(N);
 for(int j=max(0,int(floorf(lo)));j<min(c->H,int(ceilf(hi)));j++){
  xs.clear();float ry=j+.5f;
  for(int a=0,b=N-1;a<N;b=a++){
   if((p[a].y>ry)!=(p[b].y>ry))xs.push_back(mixf(p[a].x,p[b].x,(ry-p[a].y)/(p[b].y-p[a].y)));
  }
  sort(xs.begin(),xs.end());
  for(int q=1;q<int(xs.size());q+=2){
   float l=xs[q-1],r=xs[q];int L=max(0,(int)floorf(l)),U=min(c->W,(int)ceilf(r));
   for(int i=L;i<U;i++){
    int z=j*c->W+i;
    float u=(xx*i+yy*j)/S,v=(xx*j-yy*i)/S;
    v+=1.4f*noise(u*.013f,v*.027f,k+1);
    float grain=c->tooth[z],patch=noise(u*.026f,v*.059f,k+8), hair1=noise(u*.035f,v*.44f,k+185), tufts=noise(u*.014f,v*.18f,k+25),root=noise(u*.009f,v*.009f,k+600);
    float tooth=(.55f*grain+.34f*hair1+.36f*patch+.46f*tufts);
    float hue=variation*(4.f*patch+5.2f*root+1.6f*tufts);
    float val=variation*(3.7f*grain+2.8f*hair1+4.5f*tufts+5.f*patch+8.8f*root);
    float cov=min(1.f,min(i+1.f-l,r-i)),load=1.f-dry*(1.17f-tooth)+.15f*grain;
    coat(c->a[z],{R,G,B,1},cov*strength*sm(load*1.48f),val,hue);
   }
  }
 }
}
void pixels(Sheet* c,uint8_t* dst,float rough,float blur,float cotton,uint32_t seed){
 int W=c->W,H=c->H;float S=c->S;
 for(int j=0;j<H;j++)for(int i=0;i<W;i++){
   int idx=j*W+i;float x=i/S,y=j/S,T=c->tooth[idx];
   float U=noise(x*.041f,y*.041f,seed),V=noise(x*.041f,y*.041f,seed+1);
   float u=rough*S*(1.45f*U+.84f*noise(x*.18f,y*.18f,seed+82)+.61f*noise(x*.58f,y*.58f,seed+86)+.43f*T);
   float v=rough*S*(1.47f*V+.93f*noise(x*.18f,y*.18f,seed+12)+.59f*noise(x*.61f,y*.61f,seed+16)+.38f*ranxy(i,j,234));
   float I=i+u,J=j+v,r=blur*S;
   Pixel z=c->at(I,J);
   if(r>.05f){
     Pixel a=blend(c->at(I-r,J-.42f*r),c->at(I+r,J+.42f*r),.5f);
     Pixel b=blend(c->at(I+.42f*r,J-r),c->at(I-.42f*r,J+r),.5f);
     z=blend(z,blend(a,b,.5f),.58f);
   }
   float down=noise(x*.35f-.08f,y*.38f-.32f,429)-noise(x*.35f+.07f,y*.38f+.33f,429);
   float scale=cotton*(T*6.1f+ranxy(i,j)*4.3f+down*4.4f+U*1.43f);
   int m=idx*4;
   if(z.a<.002f){dst[m]=dst[m+1]=dst[m+2]=dst[m+3]=0;continue;}
   dst[m]=uint8_t(clamp(z.r/z.a+scale+.5f,0.f,255.f));
   dst[m+1]=uint8_t(clamp(z.g/z.a+scale+.5f,0.f,255.f));
   dst[m+2]=uint8_t(clamp(z.b/z.a+scale+.5f,0.f,255.f));
   dst[m+3]=uint8_t(clamp(z.a*255.f+.5f,0.f,255.f));
 }
}
}
