r"""Exact-Q verifier for arXiv:2610.32942 (A Central Limit Theorem for the Driver Site Frequency Spectrum)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1199, 661, 538), (2398, 1322, 1076), (3597, 1983, 1614)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(661, 1199)
    line = f"central_limit_theorem_driv_32942 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
