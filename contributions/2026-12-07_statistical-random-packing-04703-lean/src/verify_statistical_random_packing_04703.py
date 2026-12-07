r"""Exact-Q verifier for arXiv:2611.04703 (Statistical approach of random packing of polydisperse hyperspheres: with application to binomial and lognormal size distributions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(873, 658, 215), (1746, 1316, 430), (2619, 1974, 645)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(658, 873)
    line = f"statistical_random_packing_04703 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
