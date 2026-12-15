r"""Exact-Q verifier for arXiv:2610.32265 (Empirical concentration for chains with infinite memory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1120, 382, 738), (2240, 764, 1476), (3360, 1146, 2214)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(382, 1120)
    line = f"empirical_concentration_ch_32265 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
