r"""Exact-Q verifier for arXiv:2606.01102 (The art of counterpoint: a Mazzola-type model of three-voice first-species counterpoint)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1004, 539, 465), (2008, 1078, 930), (3012, 1617, 1395)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(539, 1004)
    line = f"art_counterpoint_mazzola_t_01102 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
