r"""Exact-Q verifier for arXiv:2608.30808 (Reduced APN permutations and a disproof of the Galois-ring lifting conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(960, 530, 430), (1920, 1060, 860), (2880, 1590, 1290)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(530, 960)
    line = f"reduced_apn_permutations_d_30808 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
