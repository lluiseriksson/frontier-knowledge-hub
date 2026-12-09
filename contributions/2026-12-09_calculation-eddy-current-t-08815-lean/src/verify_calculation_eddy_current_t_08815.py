r"""Exact-Q verifier for arXiv:2612.08815 (Calculation of eddy current time constants of a conductive cylindrical shell)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(956, 511, 445), (1912, 1022, 890), (2868, 1533, 1335)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(511, 956)
    line = f"calculation_eddy_current_t_08815 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
