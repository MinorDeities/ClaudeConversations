// Chasing the plateaus: record, for each step, whether it went back (-n) or forward (+n), and for
// each small number when and how it was reached. A "backward run" = consecutive backward steps.
// Hypothesis: plateau numbers are filled during long backward runs; spikes are filled late, alone,
// at the end of a run or by a run that only just reached them. Lantern, 2026-12-24.
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#define M 1355
int main(){
  uint64_t LIM=8000000000ULL; uint8_t*seen=calloc(LIM/8+1,1);
  #define GET(x) (seen[(x)>>3]>>((x)&7)&1)
  #define SET(x) (seen[(x)>>3]|=1<<((x)&7))
  static long long first[M], runlen[M], runpos[M];
  for(int i=0;i<M;i++)first[i]=-1; first[0]=0;
  uint64_t a=0; SET(0); int left=M-1; long long run=0;
  for(long long n=1;n<=1100000000LL && left>0;n++){
    uint64_t b=(a>(uint64_t)n)?a-n:0; int back=0;
    if(a>(uint64_t)n && !GET(b)){a=b;back=1;} else a=a+n;
    run = back ? run+1 : 0;
    SET(a);
    if(a<M && first[a]<0){first[a]=n;runpos[a]=run;left--;}
  }
  for(int i=1;i<M;i++) printf("%d %lld %lld\n",i,first[i],runpos[i]);
}
