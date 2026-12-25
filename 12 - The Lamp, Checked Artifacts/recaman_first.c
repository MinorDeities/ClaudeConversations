// First step at which each n < 1355 appears in Recaman's sequence (all do within 1.1e9 steps).
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
int main(){
  uint64_t LIM=8000000000ULL; uint8_t*seen=calloc(LIM/8+1,1);
  #define GET(x) (seen[(x)>>3]>>((x)&7)&1)
  #define SET(x) (seen[(x)>>3]|=1<<((x)&7))
  static long long first[1355]; for(int i=0;i<1355;i++)first[i]=-1; first[0]=0;
  uint64_t a=0; SET(0); int left=1354;
  for(long long n=1;n<=1100000000LL && left>0;n++){
    uint64_t b=(a>(uint64_t)n)?a-n:0;
    if(a>(uint64_t)n && !GET(b)) a=b; else a=a+n;
    SET(a); if(a<1355 && first[a]<0){first[a]=n;left--;}
  }
  for(int i=0;i<1355;i++) printf("%d %lld\n",i,first[i]);
}
