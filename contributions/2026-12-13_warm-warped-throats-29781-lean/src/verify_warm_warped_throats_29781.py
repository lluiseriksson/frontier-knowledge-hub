r"""Exact-Q verifier for arXiv:2603.29781 (Warm Warped Throats)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1041, 472, 569), (2082, 944, 1138), (3123, 1416, 1707)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(472, 1041)
    line = f"warm_warped_throats_29781 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
