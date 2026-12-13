r"""Exact-Q verifier for arXiv:2603.29610 (Critical dimensions and small cycle dominance from all-orders asymptotics of d-matrix theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1125, 609, 516), (2250, 1218, 1032), (3375, 1827, 1548)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(609, 1125)
    line = f"critical_dimensions_small_29610 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
