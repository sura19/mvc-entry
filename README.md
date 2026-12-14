# Minimum Vertex Cover: Fast Exact Graph Kernel

Exact minimum vertex cover sizes for batches of up to 64 graphs of up to
40 vertices, in pure Python 3.13 (standard library only).

The solver computes a maximum independent set instead (cover size is
`N` minus that), over vertex bitmasks, with a Tomita-style branch and
bound on the complement graph:

- a vertex with at most one neighbour left is always taken into the
  independent set;
- the remaining vertices are partitioned greedily into cliques (a
  colouring of the complement), so the number of cliques bounds what
  can still be gained, and branching takes vertices from the last
  clique first;
- when that bound is loose and a degree-2 vertex with non-adjacent
  neighbours exists, it branches on the two cases some maximum
  independent set must realise: containing the vertex, or containing
  both of its neighbours;
- connected components are solved separately, isolated vertices are
  counted directly, and a greedy minimum-degree independent set seeds
  the bound on denser graphs.

Input is read from the single file in `MAKEFUN_INPUT_DIR` (fallback
`/input`) and answers are written to the matching `.out` file in
`MAKEFUN_OUTPUT_DIR` (fallback `/output`), one integer per graph.

[![make.fun · u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![rank](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/sura19/mvc-entry/rank.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![reward](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/sura19/mvc-entry/reward.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
