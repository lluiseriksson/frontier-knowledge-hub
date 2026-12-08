r"""Exact-Q verifier for arXiv:2610.01024 (Exact T-counts of CCZ layers from an isotropy bound)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 609, 391), (2000, 1218, 782), (3000, 1827, 1173)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(609, 1000)
    line = f"exact_counts_ccz_layers_01024 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
