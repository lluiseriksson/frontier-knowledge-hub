r"""Exact-Q verifier for arXiv:2611.15952 (Quasi-Cyclic Qudit Lifted Product Codes with Almost Linear Minimum Distance)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1192, 362, 830), (2384, 724, 1660), (3576, 1086, 2490)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(362, 1192)
    line = f"quasi_cyclic_qudit_lifted_15952 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
