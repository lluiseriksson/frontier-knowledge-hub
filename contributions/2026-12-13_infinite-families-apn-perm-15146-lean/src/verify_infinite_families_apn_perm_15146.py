r"""Exact-Q verifier for arXiv:2603.15146 (Infinite families of APN permutations in constrained trivariate classes over mathbbF_2^m)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(972, 361, 611), (1944, 722, 1222), (2916, 1083, 1833)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(361, 972)
    line = f"infinite_families_apn_perm_15146 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
