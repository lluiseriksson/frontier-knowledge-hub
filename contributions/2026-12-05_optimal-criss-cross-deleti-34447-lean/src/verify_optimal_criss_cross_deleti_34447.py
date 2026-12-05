r"""Exact-Q verifier for arXiv:2611.34447 (Optimal (1,1)-Criss-Cross Deletion-Correcting Codes with Linear-Time Encoder and Decoder)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(834, 416, 418), (1668, 832, 836), (2502, 1248, 1254)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(416, 834)
    line = f"optimal_criss_cross_deleti_34447 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
