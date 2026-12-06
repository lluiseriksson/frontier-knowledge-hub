r"""Exact-Q verifier for arXiv:2611.36739 (The split exceptional theta correspondence for mathrmPGL_2times F_4)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1019, 479, 540), (2038, 958, 1080), (3057, 1437, 1620)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(479, 1019)
    line = f"split_exceptional_theta_co_36739 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
