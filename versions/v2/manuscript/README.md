# Five-robot reachability on seven- and ten-cycle cylinders

`note.tex` contains the complete article and bibliography. Build with
Tectonic 0.17.0 (`tectonic note.tex`), or use `pdflatex note.tex` twice.

Run `python3 verify.py` to reproduce `checks.txt` using only the Python
standard library. The checker enumerates normalized cycle words of
length five, tests their six-letter extensions and tests the local moves
in the four-robot traversal. The product-distance argument in the article
extends the finite certificates to arbitrary cylinder heights.

The Lean declaration [`CylinderSevenTen.result`](https://github.com/the-omega-institute/trureturing/blob/54600497c5a998de506a626581d30b0cd70681af/D5/S3/Combinatorics/Graph/GeneralPosition/CylinderSevenTen.lean#L904)
proves that both mobile general position numbers are four at every
natural height at least five. The article also gives a written argument
with finite cycle certificates that applies at heights two through four.
The row-sweep argument in Corollary 3 identifies exactly which vertices
are reachable from a five-robot placement for every height at least five.

The article is licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
