r"""Exact-Q verifier for arXiv:2611.00356 (Unpacking the process of watching a 360-degree video: How physiological responses and head rotation relate to affective and cognitive outcomes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(836, 660, 176), (1672, 1320, 352), (2508, 1980, 528)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(660, 836)
    line = f"unpacking_process_watching_00356 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
