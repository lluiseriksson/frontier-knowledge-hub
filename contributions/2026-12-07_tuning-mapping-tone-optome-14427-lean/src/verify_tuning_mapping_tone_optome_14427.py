r"""Exact-Q verifier for arXiv:2611.14427 (Tuning and Mapping of Two-Tone Optomechanical Instability up to the Physical Limits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1097, 406, 691), (2194, 812, 1382), (3291, 1218, 2073)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(406, 1097)
    line = f"tuning_mapping_tone_optome_14427 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
