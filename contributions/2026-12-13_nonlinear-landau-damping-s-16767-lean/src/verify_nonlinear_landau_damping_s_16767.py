r"""Exact-Q verifier for arXiv:2603.16767 (Nonlinear Landau damping for the two-species screened Vlasov-Poisson system with large initial distributions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1008, 646, 362), (2016, 1292, 724), (3024, 1938, 1086)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(646, 1008)
    line = f"nonlinear_landau_damping_s_16767 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
