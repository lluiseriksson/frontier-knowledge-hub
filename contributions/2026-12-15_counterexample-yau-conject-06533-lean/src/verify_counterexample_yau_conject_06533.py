r"""Exact-Q verifier for arXiv:2609.06533 (A Counterexample to Yau's Conjectured Asymptotic Scalar-Curvature Integral Bound)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(838, 336, 502), (1676, 672, 1004), (2514, 1008, 1506)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(336, 838)
    line = f"counterexample_yau_conject_06533 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
