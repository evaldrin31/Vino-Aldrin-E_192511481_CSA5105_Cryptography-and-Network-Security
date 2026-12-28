/* Vino Aldrin E, 192511481 */
// breaks a monoalphabetic cipher: start from the letter frequencies, swap two key letters, keep the swap if the text looks more like English
#include <stdio.h>
#include <string.h>
#include <stdlib.h>
#include <time.h>
static float q[456976]; static int c[20000], n, p[20000]; static long tried;
static double score(const int *k){ double s=0; for(int i=0;i<n;i++)p[i]=k[c[i]]; int h=p[0]*676+p[1]*26+p[2]; for(int i=3;i<n;i++){h=(h%17576)*26+p[i]; s+=q[h];} tried++; return s; }
int main(int argc,char**argv){
  FILE*f=fopen("quad.bin","rb"); if(!f||fread(q,4,456976,f)!=456976)return 1; fclose(f);
  int ch; while((ch=getchar())!=EOF) if(ch>='A'&&ch<='Z') c[n++]=ch-65;
  const char*fr="ETAOINSHRDLCUMWFGYPBVKJXQZ"; int cnt[26]={0},ord[26],start[26],best[26]; for(int i=0;i<n;i++)cnt[c[i]]++;
  for(int i=0;i<26;i++)ord[i]=i; for(int i=0;i<26;i++)for(int j=i+1;j<26;j++)if(cnt[ord[j]]>cnt[ord[i]]){int t=ord[i];ord[i]=ord[j];ord[j]=t;}
  for(int i=0;i<26;i++)start[ord[i]]=fr[i]-65;
  srand(argc>1?atoi(argv[1]):1); struct timespec a,b; clock_gettime(CLOCK_MONOTONIC,&a); double bs=-1e18; int runs=argc>2?atoi(argv[2]):20;
  for(int r=0;r<runs;r++){ int k[26]; memcpy(k,start,sizeof k); if(r)for(int m=0;m<8;m++){int i=rand()%26,j=rand()%26,t=k[i];k[i]=k[j];k[j]=t;}
    double s=score(k); int up=1; while(up){ up=0; for(int i=0;i<26;i++)for(int j=i+1;j<26;j++){int t=k[i];k[i]=k[j];k[j]=t; double z=score(k); if(z>s){s=z;up=1;} else {t=k[i];k[i]=k[j];k[j]=t;}} }
    if(s>bs+1e-6){bs=s;memcpy(best,k,sizeof k);clock_gettime(CLOCK_MONOTONIC,&b);printf("restart %d  score %.1f  keys tried %ld  time %.4f s\n",r,s,tried,(b.tv_sec-a.tv_sec)+(b.tv_nsec-a.tv_nsec)/1e9);} }
  clock_gettime(CLOCK_MONOTONIC,&b); printf("total keys tried %ld in %.4f s\n",tried,(b.tv_sec-a.tv_sec)+(b.tv_nsec-a.tv_nsec)/1e9);
  for(int i=0;i<n;i++)putchar(best[c[i]]+65); putchar('\n'); for(int i=0;i<26;i++)putchar(best[i]+65); putchar('\n'); }
