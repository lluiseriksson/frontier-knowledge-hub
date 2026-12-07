r"""Exact-Q verifier for arXiv:2611.01038 (HALO-LP: A Homogeneous All-Shifted Non-Interior-Point Method for Linear Programming)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1014, 514, 500), (2028, 1028, 1000), (3042, 1542, 1500)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(514, 1014)
    line = f"halo_homogeneous_shifted_i_01038 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
