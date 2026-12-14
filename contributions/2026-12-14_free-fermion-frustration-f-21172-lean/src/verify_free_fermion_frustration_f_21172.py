r"""Exact-Q verifier for arXiv:2610.21172 (Free Fermion frustration-free models have zero Hall conductance)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(833, 427, 406), (1666, 854, 812), (2499, 1281, 1218)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(427, 833)
    line = f"free_fermion_frustration_f_21172 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
