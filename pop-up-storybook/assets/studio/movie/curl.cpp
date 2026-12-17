// Inverse mapping for the turning painted leaf. Sampling all colour channels
// in one loop keeps the fibres continuous across the fold. Two analytic
// branches give the face and the verso of a twisted, cylindrical sheet.
#include <cstdint>
#include <cmath>
#include <algorithm>
using namespace std;
namespace {
struct rgba {double r,g,b,a;};
double sat(double t){return min(1.,max(0.,t));}
rgba read4(const uint8_t* p,int w,int h,double x,double y) {
 int i=int(x),j=int(y);
 if(i<0 || j<0 || i>w-2 || j>h-2)return {0,0,0,0};
 double fx=x-i,fy=y-j;
 p+=4*(w*j+i);
 double c[4];
 for(int z=0;z<4;z++){
  double a=p[z]+(p[4+z]-p[z])*fx;
  double b=p[w*4+z]+(p[w*4+4+z]-p[w*4+z])*fx;
  c[z]=a+(b-a)*fy;
 }
 return {c[0],c[1],c[2],c[3]};
}
}
extern "C" void curl(uint8_t* out,int width,int height,const uint8_t* face,const uint8_t* verso,int W,int H,double ang){
 const double co=cos(ang),s=sin(ang),bend=s*s,B=bend*1.07;
 const double dy=.11/height,dx=.17/width;
 for(int j=0;j<height;j++) {
  double y=(j+.5)*900./height;
  if(y<3||y>837)continue;
  for(int i=0;i<width;i++){
   double x=(i+.5)*1600./width;
   double A=co+bend*(.876-.378*(y-423.)/710.);
   double disc=A*A-4*B*(x-800.)/728.;
   if(disc<0)continue;
   double d=sqrt(disc),sum[4]={};
   if((A+d)<-.00001||(A-d)>2.015*B)continue;
   for(int back=0;back<2;back++){
    double u=(A+(back?d:-d))/(2.*B);
    if(u<0||u>1.003)continue;
    double lift=(117*u+27*sin(M_PI*u))*s;
    double v=(y-121.+lift)/(1.+.088*u*s);
    if(v<12||v>709)continue;
    double X=(14.+u*728.)/752.*W-.5,Y=v*H/718.-.5;
    rgba f=read4(face,W,H,X,Y);
    if(f.a<.5)continue;
    double r=f.r,g=f.g,b=f.b;
    if(back){
     rgba rev=read4(verso,W,H,X,Y);
     r=rev.r;g=rev.g;b=rev.b;
    }
    // Light rolls over the paper. The cusp catches a thin strip of light
    // with warmer reflected colour immediately behind the crest.
    const double edge=min(1.,d),k=1.-edge;
    double roll=s*(back?(-.098+.118*u):(.035-.063*u))-.125*k*k*s;
    roll+=.108*s*exp(-pow((d-.26)/.16,2.));
    double a=f.a/255.;
    auto blend=[&](int z,double c){
     sum[z]=sum[z]*(1-a)+a*max(0.,min(255.,c));
    };
    blend(0,r*(1.+roll)+4*s);
    blend(1,g*(1.+roll)-4*k*s);
    blend(2,b*(1.+roll)-13*k*s);
    sum[3]+=a*(1.-sum[3]);
   }
   if(sum[3]>.001){
    auto p=out+4*(j*width+i);
    for(int z=0;z<3;z++)p[z]=uint8_t(min(255.,.5+sum[z]/sum[3]));
    p[3]=uint8_t(.5+255.*sum[3]);
   }
  }
 }
}

// A rolling cylindrical fold in the lower right corner. Only this sheet
// casts a shadow here. Everything underneath stays in place.
// x grows away from the pin. At rest the reverse maps to (2*pin-x,y).
#include <vector>
namespace {
void soften(vector<float>& field,int W,int H,int rad){
 vector<float> tmp(field.size());
 for(int pass=0;pass<3;pass++){
   for(int j=0;j<H;j++){
     int k=W*j; double v=0;
     for(int i=-rad;i<=rad;i++)v+=field[k+max(0,i)];
     for(int i=0;i<W;i++){
       tmp[k+i]=v/(2*rad+1);
       v+=field[k+min(W-1,i+rad+1)]-field[k+max(0,i-rad)];
     }
   }
   for(int i=0;i<W;i++){
     double v=0;
     for(int j=-rad;j<=rad;j++)v+=tmp[W*max(0,j)+i];
     for(int j=0;j<H;j++){
       field[W*j+i]=v/(2*rad+1);
       v+=tmp[W*min(H-1,j+rad+1)+i]-tmp[W*max(0,j-rad)+i];
     }
   }
 }
}
}
extern "C" void corner(uint8_t* out,int W,int H,const uint8_t* front,
                       const uint8_t* back,int sw,int sh,const double* params){
 const double t=params[0],pin=params[1],ox=params[2],oy=params[3],sx=params[4];
 const double r=params[5],offset=params[6],nx=params[7],ny=params[8];
 const double scale=W/900.,s=sin(M_PI*t);
 auto sample=[&](const uint8_t* layer,double x,double y){
   if(x<pin)return rgba{};
   return read4(layer,sw,sh,((x-pin)/sx+ox)*sw/806.-.5,(y-oy)*sh/1432.-.5);
 };
 vector<float> cast(W*H);
 for(int j=0;j<H;j++)for(int i=0;i<W;i++){
   const double x=(i+.5)/scale,y=(j+.5)/scale,d=x*nx+y*ny-offset;
   if(d>r)continue;
   const double phase=asin(max(0.,d)/r);
   auto put=[&](rgba f,double brightness){
      if(f.a<.5)return;
      auto p=out+4*(j*W+i);
      double a=f.a/255.,b=(1-a)*p[3]/255.;
      const double color[]={f.r,f.g,f.b};
      for(int k=0;k<3;k++)
        p[k]=min(255.,.5+(color[k]*a*brightness+p[k]*b)/(a+b));
      p[3]=min(255.,.5+255*(a+b));
   };
   if(d>0){
     double u=r*phase-d;
     put(sample(front,x+u*nx,y+u*ny),1-.2*pow(sin(phase),2));
   }
   double u=M_PI*r-d-r*phase+max(0.,-d);
   auto f=sample(back,x+u*nx,y+u*ny);
   if(f.a<.5)continue;
   put(f,1-.029*s-.2*pow(sin(phase),2)+.079*s*exp(-pow((d/r-.43)*3,2)));
   cast[j*W+i]=f.a/255.;
 }
 soften(cast,W,H,max(1,int((2+19*s)*scale)));
 int dx=int(18*s*scale),dy=int(19*s*scale);
 for(int j=0;j<H;j++)for(int i=0;i<W;i++){
   auto p=out+4*(j*W+i);
   if(p[3]==255)continue;
   const double a=p[3]/255.,b=(1-a)*.37*sqrt(s)*cast[max(0,j-dy)*W+max(0,i-dx)];
   if(b<.002)continue;
   const int tint[]={43,24,29};
   for(int k=0;k<3;k++)p[k]=min(255.,.5+(a*p[k]+b*tint[k])/(a+b));
   p[3]=min(255.,.5+255*(a+b));
 }
}
