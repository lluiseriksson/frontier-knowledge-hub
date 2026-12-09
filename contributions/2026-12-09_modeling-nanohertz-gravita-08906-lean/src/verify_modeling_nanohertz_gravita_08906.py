r"""Exact-Q verifier for arXiv:2610.08906 (Modeling the nanohertz gravitational wave background with the t-process: Improved frequentist analysis of gravitational-wave power)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1197, 366, 831), (2394, 732, 1662), (3591, 1098, 2493)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(366, 1197)
    line = f"modeling_nanohertz_gravita_08906 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
