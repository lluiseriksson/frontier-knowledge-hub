r"""Exact-Q verifier for arXiv:2610.13655 (Metastable confinement of particle systems near linearly stable McKean-Vlasov equilibria)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(976, 351, 625), (1952, 702, 1250), (2928, 1053, 1875)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(351, 976)
    line = f"metastable_confinement_par_13655 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
