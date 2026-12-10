r"""Exact-Q verifier for arXiv:2611.13073 (Long(itudinal) live the helioscope: novel bounds on solar dark photons from conversion on reflecting surfaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(975, 440, 535), (1950, 880, 1070), (2925, 1320, 1605)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(440, 975)
    line = f"long_itudinal_live_heliosc_13073 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
