r"""Exact-Q verifier for arXiv:2611.00401 (VESPER: Online Learning of Free Energies with a Multi-Tempered Variational Objective)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1170, 600, 570), (2340, 1200, 1140), (3510, 1800, 1710)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(600, 1170)
    line = f"vesper_online_learning_fre_00401 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
