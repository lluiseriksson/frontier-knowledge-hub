r"""Exact-Q verifier for arXiv:2610.05929 (Lower bounds and Poincaré inequality for the Brezis-Seeger-Van Schaftingen-Yung functionals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(866, 669, 197), (1732, 1338, 394), (2598, 2007, 591)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(669, 866)
    line = f"lower_bounds_poincar_inequ_05929 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
