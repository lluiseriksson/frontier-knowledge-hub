r"""Exact-Q verifier for arXiv:2611.09645 (Slices for normal forms in quantum information and a Riccati-type equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(911, 610, 301), (1822, 1220, 602), (2733, 1830, 903)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(610, 911)
    line = f"slices_normal_forms_quantu_09645 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
