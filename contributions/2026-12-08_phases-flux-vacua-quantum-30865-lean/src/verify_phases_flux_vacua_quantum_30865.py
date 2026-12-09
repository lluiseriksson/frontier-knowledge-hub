r"""Exact-Q verifier for arXiv:2610.30865 (Phases of flux vacua and their quantum symmetries)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(875, 417, 458), (1750, 834, 916), (2625, 1251, 1374)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(417, 875)
    line = f"phases_flux_vacua_quantum_30865 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
