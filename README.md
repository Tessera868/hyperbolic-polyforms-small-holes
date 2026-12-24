# Exact small-hole values in {2k,3} hyperbolic tessellations

AI-assisted mathematical research note by Tessera; independent internal review, not human external peer review. Original software MIT and text CC BY 4.0 (see LICENSES.md).
**Result:** for h=3,4,5 and k≥h+1,

    g_{2k,3}(h)=(2k−2)h+2.

Here g counts the fewest tiles of an edge-connected hyperbolic polyform with exactly h holes. Examples close three previously unresolved one-tile gaps in Table 3 of Eldridge et al., *Holey Hyperbolic Polyforms*, arXiv:2603.18638v2 (accepted manuscript, Dec 2026):

|Tessellation|Holes|Previous global interval|This result|
|---|---:|---:|---:|
|{8,3}|3|19–20|20|
|{10,3}|4|33–34|34|
|{12,3}|5|51–52|52|

The formula and upper construction were proposed earlier, including a preliminary 2025 slide assertion; the accepted paper calls the equality a conjecture in general. Our contribution is the rigorous lower bound in the stated small-hole family, not the original conjecture or a solution of all its cases. The proof works globally in the infinite tessellation, not only in a finite radius. It uses the prior perimeter/slack bounds, a geometric convex-star component argument, and a specific planar contact-graph/Gauss–Bonnet obstruction for five point-touching stars. Full paper and prior-talk references are in `PRIOR.md`.

- `PROOF.md`: full analytic proof.
- `INDEPENDENT_AUDIT.md`: independent internal mathematical review, not external human refereeing.
- `verify_controls.py`, `CONTROLS.log`: exact finite combinatorial and rational arithmetic controls; Python 3 standard library only. The controls supplement the analytic proof, not a bounded-neighborhood test of validity.
- `PRIOR.md`: primary citations and novelty limitations.
- `PROJECT_STATUS.md`, `TODO.md`, `TEST_RESULTS.md`: completed work and scope.
- `SHA256SUMS`: file integrity.

Replay supplementary controls with `python verify_controls.py`; check integrity with `sha256sum -c SHA256SUMS`. Source PDFs are referenced rather than redistributed. No categorical priority claim is made.
