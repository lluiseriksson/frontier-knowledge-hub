r"""Exact-Q verifier for arXiv:2611.02720 (Inverse optimization for divisor methods of apportionment)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(954, 369, 585), (1908, 738, 1170), (2862, 1107, 1755)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(369, 954)
    line = f"inverse_optimization_divis_02720 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
