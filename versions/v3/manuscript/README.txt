Three internal arcs per node in unshifted ornaments (a partial answer to Aceska, Lort, Ripperger and Wilcher)
Haobo Ma and Wenlin Zhang, 2026. CC BY 4.0.

Build in this directory with Tectonic 0.17.0
    tectonic note.tex
Alternatively run pdflatex note.tex twice. The bibliography is inline.

Run python3 check.py with Python 3.9 or newer. The program uses exact
integers. It constructs the internal cycles on the indicated labels, assigns
all unused labels to isolated vertices, and computes every joining arc from
the internal weights. It checks the label range, injectivity, simplicity,
node counts, internal arc counts and zero weights on the union.

The 994 direct examples take s = 3 and all s from 5 through 500, using the
indicated sufficient order and seven more vertices. The orders are 13 and
48 for s = 3 and 6 respectively, 4n + 2 for the other odd cases and 4n + 20
for the other even cases. The 398 dilation examples take r = 1 through 100
at both endpoints of the base interval, counting a coincident endpoint
once, with k = 16B - n and seven more vertices.

Expected output
    All joined weights vanish.
    Direct examples: 994
    Dilation examples: 398

These finite examples illustrate attainment. The note gives the general
proof. The Lean declarations cover the universal arc lower bound, the
three-node threshold, the dilation range and the edgeless zero-node case.
