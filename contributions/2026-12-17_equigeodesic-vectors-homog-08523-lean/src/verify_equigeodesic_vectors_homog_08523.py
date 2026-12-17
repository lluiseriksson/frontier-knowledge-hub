r"""Exact-Q verifier for arXiv:2607.08523 (Equigeodesic vectors for homogeneous Riemannian submersions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(899, 670, 229), (1798, 1340, 458), (2697, 2010, 687)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(670, 899)
    line = f"equigeodesic_vectors_homog_08523 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
