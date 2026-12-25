#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
int main(){uint64_t LIM=8000000000ULL; uint8_t*seen=calloc(LIM/8+1,1);
#define GET(x) (seen[(x)>>3]>>((x)&7)&1)
#define SET(x) (seen[(x)>>3]|=1<<((x)&7))
uint64_t a=0; SET(0);
for(long long n=1;n<=1100000000LL;n++){uint64_t b=(a>(uint64_t)n)?a-n:0;
 if(a>(uint64_t)n&&!GET(b)) a=b; else a=a+n; SET(a);}
for(uint64_t x=1;x<20000000;x++) if(!GET(x)) printf("%llu\n",(unsigned long long)x);}
