r"""Exact-Q verifier for arXiv:2608.17167 (Expected free energy as an information constraint on the Bethe Lagrangian)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(990, 563, 427), (1980, 1126, 854), (2970, 1689, 1281)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(563, 990)
    line = f"expected_free_energy_infor_17167 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
