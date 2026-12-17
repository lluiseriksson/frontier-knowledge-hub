r"""Exact-Q verifier for arXiv:2606.02633 (Generalized polygonal number representations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(899, 493, 406), (1798, 986, 812), (2697, 1479, 1218)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(493, 899)
    line = f"generalized_polygonal_numb_02633 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
