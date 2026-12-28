/* Vino Aldrin E, 192511481 */
// ciphertext-only attack on a 3x3 hill cipher: a row of the inverse key gives every third plaintext letter by itself,
// so 26^3 rows are tested one at a time instead of 1.6 x 10^12 matrices
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <time.h>
#define Q (26*26*26*26)
static float quad[Q]; static double one[26]; static int c[30000],p[30000],n;
typedef struct{ double s; int r[3]; } Row;
static Row row[17576];
static int cmp(const void*a,const void*b){ double d=((Row*)b)->s-((Row*)a)->s; return d>0?1:d<0?-1:0; }
int main(int argc,char**argv){
    FILE*f=fopen("data/quad.bin","rb"); if(!f||fread(quad,4,Q,f)!=Q) return 1; fclose(f);
    for(int i=0;i<Q;i++) one[i/17576]+=pow(10,quad[i]);
    for(int i=0;i<26;i++) one[i]=log10(one[i]);
    int ch; while((ch=getchar())!=EOF) if(ch>='A'&&ch<='Z') c[n++]=ch-'A';
    int b=n/3,m=0,top=argc>1?atoi(argv[1]):40; clock_t t0=clock();
    for(int x=0;x<26;x++) for(int y=0;y<26;y++) for(int z=0;z<26;z++){
        double s=0; for(int i=0;i<b;i++) s+=one[(x*c[3*i]+y*c[3*i+1]+z*c[3*i+2])%26];
        row[m].s=s; row[m].r[0]=x; row[m].r[1]=y; row[m].r[2]=z; m++;
    }
    qsort(row,m,sizeof(Row),cmp);
    double best=-1e18; int k[3]={0,0,0}; long tried=0;
    for(int i=0;i<top;i++) for(int j=0;j<top;j++) for(int l=0;l<top;l++) if(i!=j&&j!=l&&i!=l){
        int *u=row[i].r,*v=row[j].r,*w=row[l].r;
        int d=(u[0]*(v[1]*w[2]-v[2]*w[1])-u[1]*(v[0]*w[2]-v[2]*w[0])+u[2]*(v[0]*w[1]-v[1]*w[0]))%26; if(d<0)d+=26;
        if(d%2==0||d==13) continue;
        for(int q=0;q<b;q++){ int *x=c+3*q; p[3*q]=(u[0]*x[0]+u[1]*x[1]+u[2]*x[2])%26; p[3*q+1]=(v[0]*x[0]+v[1]*x[1]+v[2]*x[2])%26; p[3*q+2]=(w[0]*x[0]+w[1]*x[1]+w[2]*x[2])%26; }
        double s=0; for(int q=3;q<3*b;q++) s+=quad[((p[q-3]*26+p[q-2])*26+p[q-1])*26+p[q]];
        tried++; if(s>best){ best=s; k[0]=i;k[1]=j;k[2]=l; }
    }
    printf("rows tested %d, matrices tested %ld, places in the list %d %d %d, %.2f s\n",m,tried,k[0]+1,k[1]+1,k[2]+1,(double)(clock()-t0)/CLOCKS_PER_SEC);
    for(int a=0;a<3;a++) printf("%d %d %d%s",row[k[a]].r[0],row[k[a]].r[1],row[k[a]].r[2],a<2?" | ":"\n");
    for(int q=0;q<b;q++) for(int a=0;a<3;a++) putchar('A'+(row[k[a]].r[0]*c[3*q]+row[k[a]].r[1]*c[3*q+1]+row[k[a]].r[2]*c[3*q+2])%26);
    putchar('\n'); return 0;
}
