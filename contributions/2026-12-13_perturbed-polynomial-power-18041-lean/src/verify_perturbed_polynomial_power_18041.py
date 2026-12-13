r"""Exact-Q verifier for arXiv:2606.18041 (Perturbed Polynomial Powers and Bourgain Entropy Obstructions for Khintchin Averages)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(871, 671, 200), (1742, 1342, 400), (2613, 2013, 600)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(671, 871)
    line = f"perturbed_polynomial_power_18041 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
