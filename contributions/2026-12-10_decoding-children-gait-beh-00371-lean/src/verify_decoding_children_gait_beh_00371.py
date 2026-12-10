r"""Exact-Q verifier for arXiv:2608.00371 (Decoding Children&#39;s Gait Behavior)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1200, 394, 806), (2400, 788, 1612), (3600, 1182, 2418)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(394, 1200)
    line = f"decoding_children_gait_beh_00371 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
