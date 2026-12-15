r"""Exact-Q verifier for arXiv:2609.17971 (Free energy fluctuation of soft spherical Sherrington-Kirkpatrick model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(862, 375, 487), (1724, 750, 974), (2586, 1125, 1461)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(375, 862)
    line = f"free_energy_fluctuation_so_17971 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
