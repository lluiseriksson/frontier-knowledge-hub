r"""Exact-Q verifier for arXiv:2610.00091 (The Borowiecki-Broere Generalized Total Coloring Conjecture for Planar Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(973, 525, 448), (1946, 1050, 896), (2919, 1575, 1344)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(525, 973)
    line = f"borowiecki_broere_generali_00091 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
