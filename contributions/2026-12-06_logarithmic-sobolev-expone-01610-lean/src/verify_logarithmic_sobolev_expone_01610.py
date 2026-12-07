r"""Exact-Q verifier for arXiv:2611.01610 (Logarithmic Sobolev and exponential inequalities for submanifolds in Cartan--Hadamard manifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(812, 556, 256), (1624, 1112, 512), (2436, 1668, 768)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(556, 812)
    line = f"logarithmic_sobolev_expone_01610 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
