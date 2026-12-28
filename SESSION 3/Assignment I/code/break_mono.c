/* Vino Aldrin E, 192511481 */
/* breaks a monoalphabetic cipher from the ciphertext alone (CSA5105 Assignment I, section 5.4)
   start from the letter frequencies, swap two key letters, keep the swap if the text looks more like English */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
#define Q (26*26*26*26)
static float quad[Q];   /* how common each four-letter group is */
static int c[20000],p[20000],n;
static long tried;
static double score(int key[]){
    double s=0;
    for(int i=0;i<n;i++) p[i]=key[c[i]];
    for(int i=3;i<n;i++) s+=quad[((p[i-3]*26+p[i-2])*26+p[i-1])*26+p[i]];
    tried++;
    return s;
}
static void swap(int *a,int *b){ int t=*a; *a=*b; *b=t; }
static double improve(int key[]){
    double s=score(key),t;
    int better=1;
    while(better){
        better=0;
        for(int i=0;i<26;i++) for(int j=i+1;j<26;j++){
            swap(&key[i],&key[j]);
            t=score(key);
            if(t>s){ s=t; better=1; }
            else swap(&key[i],&key[j]);
        }
    }
    return s;
}
int main(void){
    const char *common="ETAOINSHRDLCUMWFGYPBVKJXQZ";
    int count[26]={0},order[26],start[26],key[26],best[26]={0},ch;
    double s,top=-1e18;
    FILE *f=fopen("quad.bin","rb");
    if(!f || fread(quad,sizeof(float),Q,f)!=Q){ printf("quad.bin is missing, run make_quad.py\n"); return 1; }
    fclose(f);
    while((ch=getchar())!=EOF) if(ch>='A' && ch<='Z' && n<20000) c[n++]=ch-'A';
    for(int i=0;i<n;i++) count[c[i]]++;
    for(int i=0;i<26;i++) order[i]=i;
    for(int i=0;i<26;i++) for(int j=i+1;j<26;j++) if(count[order[j]]>count[order[i]]) swap(&order[i],&order[j]);
    for(int i=0;i<26;i++) start[order[i]]=common[i]-'A';
    clock_t t0=clock();
    for(int r=0;r<20;r++){   /* run 0 uses the frequency guess, the other runs start from a shuffled one */
        memcpy(key,start,sizeof key);
        if(r) for(int m=0;m<8;m++) swap(&key[rand()%26],&key[rand()%26]);
        s=improve(key);
        if(s>top+1e-6){
            top=s; memcpy(best,key,sizeof key);
            printf("best key so far: run %d, %ld keys tried, %.4f s\n",r,tried,(double)(clock()-t0)/CLOCKS_PER_SEC);
        }
    }
    printf("all 20 runs: %ld keys tried, %.4f s\n",tried,(double)(clock()-t0)/CLOCKS_PER_SEC);
    for(int i=0;i<n;i++) putchar('A'+best[c[i]]);
    putchar('\n');
    return 0;
}
