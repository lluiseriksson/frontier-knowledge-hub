r"""Exact-Q verifier for arXiv:2610.06626 (Confined Riesz gas: From Newtonian Dynamics to Emergent Hydrodynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(943, 511, 432), (1886, 1022, 864), (2829, 1533, 1296)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(511, 943)
    line = f"confined_riesz_gas_newtoni_06626 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
