#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#define LO 1007240ULL
#define HI 1007290ULL
int main(){uint64_t LIM=8000000000ULL; uint8_t*seen=calloc(LIM/8+1,1);
#define GET(x) (seen[(x)>>3]>>((x)&7)&1)
#define SET(x) (seen[(x)>>3]|=1<<((x)&7))
static long long first[HI-LO+1]; static char dir[HI-LO+1]; for(int i=0;i<=HI-LO;i++)first[i]=-1;
uint64_t a=0; SET(0);
for(long long n=1;n<=1100000000LL;n++){uint64_t b=(a>(uint64_t)n)?a-n:0; int back=0;
 if(a>(uint64_t)n&&!GET(b)){a=b;back=1;} else a=a+n; SET(a);
 if(a>=LO&&a<=HI&&first[a-LO]<0){first[a-LO]=n;dir[a-LO]=back?'-':'+';}}
for(uint64_t x=LO;x<=HI;x++) printf("%llu %lld %c\n",(unsigned long long)x,first[x-LO],first[x-LO]<0?'.':dir[x-LO]);}
