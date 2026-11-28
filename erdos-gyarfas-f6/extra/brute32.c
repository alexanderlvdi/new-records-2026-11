/* Independent exact search for cycles of length exactly 32, NO window lemma (verifier, from the statement only).
 * Meet in the middle: a simple cycle of length 32 through its minimum vertex s has an antipodal vertex m at distance
 * 16 along the cycle; the two arcs are simple paths s..m of 16 edges with disjoint interiors. For each s we list all
 * simple paths of 16 edges from s through vertices > s, bucket them by endpoint m, and test pairs with disjoint interiors.
 * Exact: every 32-cycle is found (its minimum vertex is s, its antipode is m), and every pair found is a 32-cycle.
 * Also counts 16-cycles the same way as a self-test (lengths 2*8 = 16: paths of 8 edges).
 * usage: brute32 graph.edges HALF     (HALF = 8 -> counts 16-cycles, HALF = 16 -> counts 32-cycles)
 * build: gcc -O2 -static -o brute32 brute32.c
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int N, M, deg[20000], adj[20000][3];
static int H;               /* half length */
static int path[64];
static int *head, *nxt, *pathid, *pathsv; /* bucket lists */
static int npaths;
static int stamp[20000], curstamp = 1;
static long long npairs = 0;
static int s0;
static int *P; /* stored paths: H+1 vertices each */
static int cap;
static void dfs(int v, int d) {
    if (d == H) {
        int m = v;
        int id = npaths++;
        if (npaths > cap) { fprintf(stderr, "cap\n"); exit(3); }
        memcpy(P + (size_t)id * (H + 1), path, sizeof(int) * (H + 1));
        nxt[id] = head[m]; head[m] = id;
        return;
    }
    for (int i = 0; i < 3; i++) {
        int w = adj[v][i];
        if (w <= s0) continue; /* all vertices of the cycle other than its minimum s0 must exceed s0 */
        if (stamp[w] == s0 + 1000000) continue; /* on the current path */
        stamp[w] = s0 + 1000000; path[d + 1] = w;
        dfs(w, d + 1);
        stamp[w] = 0;
    }
}
int main(int argc, char **argv) {
    FILE *f = fopen(argv[1], "r");
    H = atoi(argv[2]);
    if (!f || H < 2 || H > 20) return 2;
    if (fscanf(f, "%d %d", &N, &M) != 2) return 2;
    for (int i = 0; i < M; i++) {
        int a, b;
        if (fscanf(f, "%d %d", &a, &b) != 2) return 2;
        if (a == b || deg[a] >= 3 || deg[b] >= 3) { printf("not simple cubic\n"); return 1; }
        adj[a][deg[a]++] = b; adj[b][deg[b]++] = a;
    }
    for (int v = 0; v < N; v++) if (deg[v] != 3) { printf("not cubic\n"); return 1; }
    cap = 3 * (1 << (H > 16 ? 16 : H)) * 2; /* generous per-start bound for paths of H edges */
    if (H >= 16) cap = 3 * (1 << H); /* paths of H edges from s: at most 3*2^(H-1) */
    P = malloc(sizeof(int) * (size_t)cap * (H + 1));
    nxt = malloc(sizeof(int) * cap);
    head = malloc(sizeof(int) * N);
    if (!P || !nxt || !head) { printf("oom\n"); return 3; }
    long long cyc = 0;
    for (s0 = 0; s0 < N; s0++) {
        for (int i = 0; i < N; i++) head[i] = -1;
        npaths = 0;
        path[0] = s0;
        stamp[s0] = s0 + 1000000;
        dfs(s0, 0);
        stamp[s0] = 0;
        /* test pairs with the same endpoint and disjoint interiors */
        for (int m = 0; m < N; m++) {
            if (head[m] < 0 || head[m] == -1) continue;
            for (int a = head[m]; a != -1; a = nxt[a]) {
                int *pa = P + (size_t)a * (H + 1);
                curstamp++;
                for (int i = 1; i < H; i++) stamp[pa[i]] = -curstamp; /* mark interior of a */
                for (int b = nxt[a]; b != -1; b = nxt[b]) {
                    int *pb = P + (size_t)b * (H + 1);
                    int ok = 1;
                    for (int i = 1; i < H && ok; i++) if (stamp[pb[i]] == -curstamp) ok = 0;
                    npairs++;
                    if (ok) cyc++;
                }
                for (int i = 1; i < H; i++) stamp[pa[i]] = 0;
            }
        }
        for (int i = 0; i < N; i++) if (head[i] != -1) head[i] = -1;
    }
    /* each cycle is found once per (unordered pair of arcs); report */
    printf("N=%d M=%d half=%d cycle_length=%d disjoint_path_pairs=%lld (cycles through minimal vertex, each counted once per antipode pair)\n",
           N, M, H, 2 * H, cyc);
    printf("VERDICT_EXACT: %s\n", cyc == 0 ? "NO_CYCLE_OF_THIS_LENGTH" : "CYCLE_EXISTS");
    return 0;
}
