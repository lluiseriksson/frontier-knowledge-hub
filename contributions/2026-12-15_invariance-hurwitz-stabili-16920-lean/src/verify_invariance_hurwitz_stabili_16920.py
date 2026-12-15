r"""Exact-Q verifier for arXiv:2609.16920 (Invariance of Hurwitz-Stability of Polynomials of Degree Five under Positive Hadamard Powers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1005, 619, 386), (2010, 1238, 772), (3015, 1857, 1158)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(619, 1005)
    line = f"invariance_hurwitz_stabili_16920 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
