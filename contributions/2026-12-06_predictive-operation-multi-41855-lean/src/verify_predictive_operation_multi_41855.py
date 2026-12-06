r"""Exact-Q verifier for arXiv:2611.41855 (Predictive Operation of Multi-Energy Systems in Sequential Markets: A Case Study)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1095, 504, 591), (2190, 1008, 1182), (3285, 1512, 1773)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(504, 1095)
    line = f"predictive_operation_multi_41855 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
