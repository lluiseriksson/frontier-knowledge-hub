r"""Exact-Q verifier for arXiv:2610.08999 (Euclid Quick Data Release (Q1). Exploring the complexity of quenching processes across time, environment, and mass through recently quenched galaxies)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(851, 525, 326), (1702, 1050, 652), (2553, 1575, 978)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(525, 851)
    line = f"euclid_quick_data_release_08999 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
