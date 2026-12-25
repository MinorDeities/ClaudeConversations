// How quickly does Recaman's sequence fill in the integers? Track the smallest number not yet
// visited as the sequence runs. (Whether it ever visits every number is an open question.)
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
int main(int argc,char**argv){
  long long steps=atoll(argv[1]); uint64_t LIM=8000000000ULL; // bits
  uint8_t*seen=calloc(LIM/8+1,1); if(!seen){puts("nomem");return 1;}
  #define GET(x) (seen[(x)>>3]>>((x)&7)&1)
  #define SET(x) (seen[(x)>>3]|=1<<((x)&7))
  uint64_t a=0,smallest=1,maxv=0; SET(0);
  long long report=10;
  for(long long n=1;n<=steps;n++){
    uint64_t b=(a>(uint64_t)n)?a-n:0;
    if(a>(uint64_t)n && !GET(b)) a=b; else a=a+n;
    if(a>=LIM){printf("overflow at n=%lld\n",n);break;}
    SET(a); if(a>maxv)maxv=a;
    while(GET(smallest)) smallest++;
    if(n==report){printf("n=%-12lld smallest unvisited=%-10llu max so far=%llu\n",n,(unsigned long long)smallest,(unsigned long long)maxv);report*=10;}
  }
}
