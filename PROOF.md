# Exact small-hole values in the {2k,3} hyperbolic tessellations

**Independently reviewed mathematical research note (internal review, not external peer review).**

We prove a family of cases of the punctured-polyform conjecture in Summer Eldridge, Adithya Prabha, Aiden Roger, Cooper Roger, Érika Roldán and Rosemberg Toalá-Enríquez, *Holey Hyperbolic Polyforms*, arXiv:2603.18638v2, 15 Dec 2026 (final version accepted by the Electronic Journal of Combinatorics). The reference is referred to as EPRRRT below. In particular the result closes three one-tile gaps in their Table 3. Their construction and their perimeter inequalities are crucial prior inputs; the present contribution is the global lower bound for these small-hole cases, not the construction, the conjectured general formula, or the previously certified entries of Table 3.

## Statement

A {p,q}-polyform is a finite edge-connected collection of tiles in the regular hyperbolic tessellation of p-gons with q meeting at each vertex. A hole is a bounded connected component of its complement. Use g_{p,q}(h) for the minimum size of such polyforms with exactly h holes, as in EPRRRT.

**Theorem.** For every h in {3,4,5} and every integer k≥h+1,

    g_{2k,3}(h) = (2k−2)h+2.

For example g_{8,3}(3)=20, g_{10,3}(4)=34, and g_{12,3}(5)=52, replacing the respective lower/upper pairs 19/20, 33/34, 51/52 in EPRRRT v2 Table 3. We do not claim the conjecture on all k,h, nor the asymptotic conjecture.

## 1. Upper bound and reduction to isolated hole tiles

Throughout put p=2k. EPRRRT Theorem 1.8 gives

    g_{p,3}(h) ≤ [P_min^{p,k}(h)+(p−2)h]/2+1.

Here P_min is the minimum perimeter of a connected polyform of the indicated size. Such a polyform exists in the infinite tiling, and any connected polyform with h tiles has at least h−1 shared edges. Hence P_min^{p,k}(h)≤ph−2(h−1)=(p−2)h+2, yielding the required upper bound. This is the existing punctured-polyform construction, not a new construction.

Suppose for contradiction that a {p,3}-polyform A has h holes and n≤(p−2)h+1 tiles. Let po(A) denote its outer perimeter, let H_j be its holes with boundary perimeters per(H_j), and let i(A) count vertices of the tiling surrounded by three A-tiles. EPRRRT Lemma 5.5 and its subsequent slack inequality supply

    (p−2)n=(p+2)h−2+po(A)+2i(A)+Σ_j[per(H_j)−p],
    po(A)≥P_min^{p,3}(n+h).

Every summand on the right beyond the perimeters is nonnegative; in particular any hole of at least two tiles contributes at least p−2 to Σ_j[per(H_j)−p] (EPRRRT, explanation after Theorem 5.6). Define the total upper slack

    D=(p−2)n+2−(p+2)h−P_min^{p,3}(n+h).

Then D≥Σ_j[per(H_j)−p]. EPRRRT Lemma 4.4, strict for n+h>1, gives

    P_min^{p,3}(N) > (p−2−2/β)N+2+2/β,
    β=(1+√(1−4/(p−2)))/2.

Since β(1−β)=1/(p−2), we obtain

    D < (2/β)[n+h−1−pβh]
      ≤ (2h/β)[p(1−β)−1]
      = (2h/β)[p/((p−2)β)−1].                         (1)

For a uniform bound (supplied during independent review), put z=1−β and t=2/(p+1). Both lie in [0,1/2); p≥8. We have z(1−z)=1/(p−2), while

    t(1−t)=2(p−1)/(p+1)^2 > 1/(p−2),

because p²−8p+3>0 for p≥8. Since z↦z(1−z) is increasing on this interval, z<t. Hence p(1−β)−1=pz−1<1−z=β. Substituting in (1),

    D < 2h ≤ p−2,

where the last inequality uses h≤k−1=(p−2)/2. This reduction in fact works for every h<k and p≥8, although our subsequent component counting is limited to h=3,4,5. No hole of two or more tiles is possible. All h holes consist of one tile each.

## 2. The convex star polygons in the triangular dual

Use the dual {3,p} tessellation, where each A-tile or hole tile corresponds to a vertex. A single-tile hole is surrounded across its p edges by A-tiles, so every neighbor of its dual vertex belongs to A. Distinct single-tile holes cannot share an edge; consequently their dual vertices are independent in the triangular graph.

At a hole center z, take the closed union S_z of the p triangles of the {3,p} tessellation incident to z. Its boundary connects the p neighbors of z in their cyclic order. This is a regular geodesic p-gon of the same shape as a tile in the {p,k} tessellation: each triangular face has angles 2π/p=π/k, and each boundary corner of S_z is the union of two of these angles, hence 2π/k. In particular S_z is convex. Its vertices are exactly the p neighbors of the hole center, all corresponding to tiles of A. Thus

    n ≥ | ∪_z Vert(S_z) |.                            (2)

The star interiors of distinct holes are disjoint, because both dual vertices could belong to one triangle only if they were adjacent. More precisely, the interior of each star is a union of triangular face interiors and internal mesh edges; common interiors of two stars would contain an interior shared triangle. The intersections of two closed stars consist of mesh vertices and full mesh edges. Two convex polygons with disjoint interiors have intersection contained in a line (otherwise the convex hull of three noncollinear common points has nonempty interior). Since each star has strict corners, the intersection is either empty, one mesh vertex, or one full mesh edge. In particular two stars cannot meet in two distinct vertices without sharing an edge.

Partition the hole stars into their edge-connected components, joining stars if they share a full edge. Call these coarse components. Stars from different components cannot share edges. By the coned representation of the {3,2k} tessellation in Section 5 of EPRRRT, a coarse component is an actual edge-connected {p,k}-polyform. Indeed, choose any one star center as a white center of one such representation, using regular vertex-transitivity of the triangular tessellation. A star sharing one of its full boundary edges is centered at the opposite vertex of the triangle on the other side of that edge. In this representation a mesh triangle has exactly one white center; the first star's boundary edge joins two gray vertices, so the opposite center on the other side is white. Propagating across shared edges puts all stars of the component on tiles of that same coarse {p,k} tessellation. No assertion that different coarse components share the same representation is needed.

## 3. Geometry of a small coarse component

Let s be the number of tiles in a coarse component; here s≤h<k. We prove its vertex count is (p−2)s+2.

First the dual graph of the {p,k} tessellation is the {k,p} tessellation, of girth at least k. For completeness, if a simple cycle has length b, consider the planar disk formed by the bounded faces inside this cycle. Let I be the number of interior vertices and F the number of k-gonal faces in this disk. Writing E for its number of edges, Euler and face incidence give

    I+b−E+F=1,       kF=2E−b,
    (k−2)F=2I+b−2.

The degree bound inside the disk gives 2E≥pI+2b (interior vertices have degree p; boundary vertices have at least degree 2). Thus kF≥pI+b. Eliminating F yields

    [2k/(k−2)−p] I + 2(b−k)/(k−2) ≥0.

When b<k this is impossible, since 2k/(k−2)≤4<p. The disk is finite by local finiteness and boundedness of the hyperbolic polygon enclosed by the simple cycle. Therefore the girth is at least k. A connected dual subgraph on s<k vertices is a tree, so the coarse component has exactly s−1 shared edges.

We also need to rule out holes in this component, without assuming that vertex contacts cannot create holes. A connected induced adjacency graph on s+1≤k tiles of {p,k} has at most s+1 edges: for fewer than k vertices it is a tree; at k it is a tree or a k-cycle, since any cycle must already use all k vertices and an extra chord creates a shorter cycle. Thus every such polyform has perimeter at least (p−2)(s+1), so P_min^{p,k}(s+1)≥(p−2)(s+1). By EPRRRT Lemma 2.1 and monotonicity of P_min for p>3, if the coarse component had H≥1 holes,

    H ≤ M_{p,k}(s,H) ≤ M_{p,k}(s,1)
      = [(p−2)s+2−P_min^{p,k}(s+1)]/p
      ≤ (4−p)/p <0,

a contradiction. This use of the perimeter inequality is independent of any presupposed monotonicity of the minimum-size function g. (The disk girth and this no-hole argument were supplied during independent review.)

With no holes, Euler applied to the coarse component gives v−e+s=1. Counting distinct edges gives e=ps−(s−1)=(p−1)s+1. Hence

    v=(p−2)s+2.                                      (3)

We will also use convexity of small connected pieces of this coarse component. A pair of edge-adjacent coarse tiles is a convex polygonal disk for k≥4: they meet on a full edge, and the only possibly larger boundary angles are the two endpoints of the joining edge, where the sum is 4π/k≤π. For k≥6, a connected triple is likewise convex. Its dual graph is a path. The first two adjacent tiles form a convex disk with boundary corners strictly below π (4π/k≤2π/3), and the third tile shares a full edge with that disk. Since both the disk and the third tile are convex with disjoint interiors and the former has no consecutive collinear edges, their intersection is exactly that edge: any longer collinear shared segment could only continue along a collinear consecutive boundary edge, and any third noncollinear common point would create an overlapping interior. Gluing along the edge makes a simple polygon with all boundary angles at most 6π/k≤π. Thus it is convex. We only need pieces of sizes one, two, or three; convexity of larger components is not assumed. The simple geodesic polygon criterion (all interior angles ≤π implies convexity) can also be seen in the Klein model, where geodesics are Euclidean straight segments and the sign of each turn is unchanged.

## 4. Bounding contacts between different components

Let the coarse components have sizes s_1,...,s_c. By (3), the sum of their separate vertex counts is (p−2)h+2c. The loss when taking their union is at most the sum of pairwise cardinalities of component vertex-set intersections: at a vertex shared by r components its actual loss r−1 is no greater than binom(r,2). We will show the total loss is at most 2(c−1), except that the all-singleton h=5 case is treated in Section 5. This will imply (2) gives n≥(p−2)h+2, a contradiction.

Split a component into pieces of at most three edge-connected coarse tiles when these pieces are convex. Pieces in different components cannot share a mesh edge, regardless of their respective local coarse representations; indeed every mesh edge they contain in common would be a shared edge of constituent stars, contrary to component separation. Since the pieces are convex and their interiors are disjoint (their constituent star interiors are disjoint), any pair of pieces from different components meets at most one mesh vertex. In detail, if they meet at two distinct vertices, convexity includes their joining segment, which must lie in the intersection of their polygonal meshes; disjoint interiors would force at least one common mesh edge. Thus if component j is covered by a_j convex pieces, the loss between components is bounded above by Σ_{i<j} a_i a_j; dropping duplication within pieces only overestimates. No assumption on the connectivity of the total collection is required.

For h=3, every nontrivial split has component sizes at most two, hence a_j=1 for each. Cases 2+1 and 1+1+1 give losses at most 1 and 3, respectively, within 2(c−1).

For h=4 and k≥5, the only component of size more than two in a nontrivial split is a 3-tile component in partition 3+1. Split it into one adjacent pair and the remaining singleton, both convex. The loss bound is 2. Splits 2+2, 2+1+1, and 1+1+1+1 have all components convex, and the loss bounds are 1,3,6, respectively. All are at most 2(c−1).

For h=5 and k≥6, a component of size 3 is convex by the previous section. A 4-tile component (only appearing in partition 4+1) can be split into a connected triple and one leaf singleton, both convex. This gives loss at most 2. The splits 3+2, 3+1+1, 2+2+1, and 2+1+1+1 all have convex components, giving bounds 1,3,3,6, respectively, within 2(c−1). If c=1 there is no loss for any h. The remaining partition 1+1+1+1+1 is handled next.

## 5. Five isolated stars cannot have nine vertex savings

Here h=5, k≥6, and no pair of stars shares an edge. Therefore every pair has at most one common vertex. At each contact vertex shared by r≥2 stars, the loss in their union is r−1. Let t be the number of distinct shared vertices and define

    S=Σ(r−1),   E=Σr=t+S,   B=Σ binom(r,2)≤10.

We show S≤8. Form the bipartite planar incidence graph with a node for each of the five hole centers and each shared vertex, and edges the spokes joining a hole center to its shared vertices. Spokes lie in their own star, intersect only at common endpoints, and are actual edges of the triangular tessellation, so this is a planar simple graph. Because two hole stars meet in at most one vertex, the graph has no 4-cycle. Being bipartite, it has girth at least six (or no cycles). The standard planar bound gives E≤3(5+t−2)/2. To cover disconnected or acyclic cases: connect distinct components in the plane by new edges without creating cycles; for a connected graph containing a cycle every face walk has length at least six, and a forest on ≥5 vertices directly satisfies the same bound. Thus

    S≤t/2+9/2.

Since t≤S≤B≤10, S≥9 implies t≥9; S≥10 would imply t≥11, impossible. Hence S=9 and t=9, all shared vertices have r=2. Suppress these degree-two shared vertices in the incidence graph to obtain the embedded contact graph on five hole centers: it is simple and planar with exactly nine edges, so is maximal planar, has connected embedding and every face boundary a triangle (Euler's formula, or the graph is K5 with one edge removed). Every contact is between exactly two stars at a unique mesh vertex. In the original embedding each edge of the contact graph is a two-spoke path through that vertex. The outer face uses three centers, so at least one star center is an interior vertex of this contact graph; all faces incident to such a center are bounded triangles.

We show that in any bounded triangular contact face every participating star contributes exactly one of its boundary edges to the gap between stars. Consider the simple Jordan curve given by the six spokes forming this triangular face. Each of the three stars intersects that face in the sector between the two spokes at its center; the corresponding part of its boundary is the mesh-edge arc between the two contact vertices in this face sector. The other boundary arc is on the other side. There is no additional contact spoke inside the sector (consecutive edges of the face). The three such arcs form a simple closed polygonal curve: any pair of the three star boundaries meets at precisely its designated contact vertex, which is distinct from the other two. Their enclosed gap lies within the bounded face, exterior to these three stars. No other star interior can cross the Jordan curve formed by their spokes: the spokes lie in participating star interiors except at contacts, and all star interiors are disjoint. No other star has a contact at these vertices (r=2); its center cannot be in the face (by definition). Thus the enclosed gap is a positive-area bounded polygon. In particular at each contact corner there is at least one triangular mesh angle π/k facing the gap, since the two stars meet only at a point rather than along an edge. Its boundary is geodesic along mesh edges.

At any intermediate corner of a star arc, the gap's interior angle is 2π−2π/k (the gap is on the exterior side of the star), and the signed exterior turn is −π+2π/k. At each of the three contact corners the gap's interior angle is at least π/k, so the turn is at most π−π/k. If even one intermediate corner occurred, the sum of exterior turns would therefore be at most

    3(π−π/k)+(−π+2π/k) = 2π−π/k <2π,

with any further intermediate corners decreasing the sum. This contradicts Gauss–Bonnet for a positive-area simple geodesic polygon of the hyperbolic plane, which gives a sum of signed exterior turns strictly greater than 2π (curvature normalized to −1). Hence no intermediate corner occurs: all three arcs have exactly one mesh edge.

Now take an interior star center in the contact graph. All its incident faces are bounded triangular faces. Their sectors partition the star boundary into arcs between cyclically consecutive contact vertices, and the preceding argument makes each arc one edge. This would give the polygon p equal to the degree of its center in the contact graph, which is at most 4. But p≥12, a contradiction. The assumption S≥9 is impossible, so S≤8=2(h−1), as needed.

## 6. Conclusion, scope, and attribution

Equations (2) and (3) and the component loss estimates show n≥(p−2)h+2 in every claimed case. Section 1 ruled out a smaller counterexample with non-singleton holes. Combined with EPRRRT's upper construction this proves the theorem.

The exact result is an all-configurations analytic argument, not bounded-neighborhood enumeration. The small integer check program supplements the algebra and case distinctions. It does not replace the geometric proof. The new conclusion concerns the stated region h=3,4,5 and k≥h+1 only. EPRRRT v2 is the latest primary result retrieved on 24 Dec 2026; their general equality remains explicitly Conjecture 5.4. A preliminary May 2025 MEGL slide presentation already displayed the full equality as a theorem based on the puncturing construction; that slide does not supply a lower bound covering mixed coarse components, and the later accepted paper expressly treats equality as conjectural and lists the three gaps above. We therefore credit both the earlier proposed equality and its construction, and claim only the present rigorous small-hole case verification, not a first proposal of the formula or a complete solution of the original conjecture.
