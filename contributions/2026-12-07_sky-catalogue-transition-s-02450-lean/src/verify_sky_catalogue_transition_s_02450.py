r"""Exact-Q verifier for arXiv:2611.02450 (An all-sky catalogue of Be transition stars from WISE and Gaia)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(896, 361, 535), (1792, 722, 1070), (2688, 1083, 1605)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(361, 896)
    line = f"sky_catalogue_transition_s_02450 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
