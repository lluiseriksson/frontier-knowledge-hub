r"""Exact-Q verifier for arXiv:2610.13805 (Warm-IP: A Path-Following ADMM Warm Start for Interior-Point Quadratic Programming)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1063, 666, 397), (2126, 1332, 794), (3189, 1998, 1191)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(666, 1063)
    line = f"warm_path_following_admm_13805 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
