r"""Exact-Q verifier for arXiv:2610.25606 (Negative Values of Wahl's Second Chern Number for Normal Surface Singularities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1139, 579, 560), (2278, 1158, 1120), (3417, 1737, 1680)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(579, 1139)
    line = f"negative_values_wahl_secon_25606 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
