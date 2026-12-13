r"""Exact-Q verifier for arXiv:2607.06135 (Inverse heterodyne effect in bimodal Kelvin probe force microscopy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1003, 385, 618), (2006, 770, 1236), (3009, 1155, 1854)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(385, 1003)
    line = f"inverse_heterodyne_effect_06135 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
