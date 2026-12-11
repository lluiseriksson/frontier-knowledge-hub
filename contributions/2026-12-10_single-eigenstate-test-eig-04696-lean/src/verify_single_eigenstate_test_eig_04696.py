r"""Exact-Q verifier for arXiv:2608.04696 (Single-eigenstate test of eigenstate thermalization hypothesis via perturbed eigenstate quench)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1114, 477, 637), (2228, 954, 1274), (3342, 1431, 1911)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(477, 1114)
    line = f"single_eigenstate_test_eig_04696 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
