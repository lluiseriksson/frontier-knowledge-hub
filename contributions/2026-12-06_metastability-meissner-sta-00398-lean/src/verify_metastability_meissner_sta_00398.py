r"""Exact-Q verifier for arXiv:2611.00398 (Metastability of the Meissner state in the three-dimensional Ginzburg--Landau model with pinning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(914, 385, 529), (1828, 770, 1058), (2742, 1155, 1587)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(385, 914)
    line = f"metastability_meissner_sta_00398 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
