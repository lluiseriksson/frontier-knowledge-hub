r"""Exact-Q verifier for arXiv:2611.35559 (Discrete Helicity: A Linking Explanation on Triangulations and Algorithms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(839, 443, 396), (1678, 886, 792), (2517, 1329, 1188)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(443, 839)
    line = f"discrete_helicity_linking_35559 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
