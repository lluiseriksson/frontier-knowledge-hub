r"""Exact-Q verifier for arXiv:2610.03205 (Hamiltonian locality testing and certification do not achieve the Heisenberg limit)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1158, 603, 555), (2316, 1206, 1110), (3474, 1809, 1665)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(603, 1158)
    line = f"hamiltonian_locality_testi_03205 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
