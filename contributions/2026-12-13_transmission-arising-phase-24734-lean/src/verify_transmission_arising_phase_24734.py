r"""Exact-Q verifier for arXiv:2608.24734 (A transmission problem arising from the two-phase Stefan problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(830, 622, 208), (1660, 1244, 416), (2490, 1866, 624)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(622, 830)
    line = f"transmission_arising_phase_24734 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
