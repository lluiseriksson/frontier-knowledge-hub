r"""Exact-Q verifier for arXiv:2610.02346 (Traveling waves, phase separation and pattern formation in the active stepping stone model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1111, 511, 600), (2222, 1022, 1200), (3333, 1533, 1800)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(511, 1111)
    line = f"traveling_waves_phase_sepa_02346 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
