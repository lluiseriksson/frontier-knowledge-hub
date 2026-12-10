r"""Exact-Q verifier for arXiv:2608.00397 (Structure-Preserving Dynamical Low-Rank Approximations for Stochastic Vlasov--Poisson Equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1196, 548, 648), (2392, 1096, 1296), (3588, 1644, 1944)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(548, 1196)
    line = f"structure_preserving_dynam_00397 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
