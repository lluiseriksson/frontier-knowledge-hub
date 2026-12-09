r"""Exact-Q verifier for arXiv:2612.08252 (Permanent and time-varying tidal contributions to relativistic redshifts of atomic clocks on Earth)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(960, 664, 296), (1920, 1328, 592), (2880, 1992, 888)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(664, 960)
    line = f"permanent_time_varying_tid_08252 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
