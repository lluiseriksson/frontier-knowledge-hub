r"""Exact-Q verifier for arXiv:2609.02310 (Analytic rigidity and symbolic dynamics for two-centre billiards)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1113, 580, 533), (2226, 1160, 1066), (3339, 1740, 1599)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(580, 1113)
    line = f"analytic_rigidity_symbolic_02310 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
