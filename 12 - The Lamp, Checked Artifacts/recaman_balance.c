#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
int main(){uint64_t LIM=8000000000ULL; uint8_t*seen=calloc(LIM/8+1,1);
#define GET(x) (seen[(x)>>3]>>((x)&7)&1)
#define SET(x) (seen[(x)>>3]|=1<<((x)&7))
uint64_t a=0; SET(0); long long bal=0;
for(long long n=1;n<=1000000000LL;n++){uint64_t b=(a>(uint64_t)n)?a-n:0;
 if(a>(uint64_t)n&&!GET(b)){a=b;bal--;} else {a=a+n;bal++;} SET(a);
 if(n%200000==0) printf("%lld %lld %llu\n",n,bal,(unsigned long long)a);}}
