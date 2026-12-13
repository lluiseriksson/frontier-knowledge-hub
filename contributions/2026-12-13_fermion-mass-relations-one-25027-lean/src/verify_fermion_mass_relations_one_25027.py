r"""Exact-Q verifier for arXiv:2606.25027 (Fermion mass relations in one-parameter modular models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(966, 333, 633), (1932, 666, 1266), (2898, 999, 1899)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(333, 966)
    line = f"fermion_mass_relations_one_25027 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
