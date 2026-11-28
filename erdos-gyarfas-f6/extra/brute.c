/* Independent brute-force cycle counter (verifier, written from the statement only; NO window lemma).
 * Input: file "N M" then M lines "a b" (simple cubic graph). Counts, for every cycle length L in 3..16,
 * the number of closed non-backtracking simple walks (each undirected cycle is counted twice).
 * Every cycle is found from its minimum vertex s (all other vertices > s), so the count is exact.
 * usage: brute graph.edges      build: gcc -O2 -static -o brute brute.c
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define MAXL 16
static int N, M, deg[20000], adj[20000][3];
static char vis[20000];
static long long cnt[MAXL + 1];
static int s0;
static void dfs(int v, int d) { /* d = number of edges from s0 to v */
    for (int i = 0; i < 3; i++) {
        int w = adj[v][i];
        if (w == s0) { if (d + 1 >= 3 && d + 1 <= MAXL) cnt[d + 1]++; continue; }
        if (w < s0 || vis[w] || d + 1 >= MAXL) continue;
        vis[w] = 1; dfs(w, d + 1); vis[w] = 0;
    }
}
int main(int argc, char **argv) {
    FILE *f = fopen(argv[1], "r");
    if (!f) { printf("cannot open\n"); return 2; }
    if (fscanf(f, "%d %d", &N, &M) != 2) return 2;
    if (N > 20000) { printf("too big\n"); return 2; }
    for (int i = 0; i < M; i++) {
        int a, b;
        if (fscanf(f, "%d %d", &a, &b) != 2) return 2;
        if (a == b || a < 0 || b < 0 || a >= N || b >= N || deg[a] >= 3 || deg[b] >= 3) { printf("not simple cubic\n"); return 1; }
        adj[a][deg[a]++] = b; adj[b][deg[b]++] = a;
    }
    for (int v = 0; v < N; v++) if (deg[v] != 3) { printf("not cubic at %d\n", v); return 1; }
    for (int v = 0; v < N; v++) {  /* simple: no multi-edge */
        for (int i = 0; i < 3; i++) for (int j = i + 1; j < 3; j++) if (adj[v][i] == adj[v][j]) { printf("multi-edge\n"); return 1; }
    }
    for (s0 = 0; s0 < N; s0++) { vis[s0] = 1; dfs(s0, 0); vis[s0] = 0; }
    printf("N=%d M=%d\n", N, M);
    for (int L = 3; L <= MAXL; L++) printf("directed closures length %d: %lld\n", L, cnt[L]);
    return 0;
}
