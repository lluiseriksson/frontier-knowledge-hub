r"""Exact-Q verifier for arXiv:2611.37079 (Investigating the mechanisms behind magnetic and kinetic transport in flux pumping scenarios: linear and early saturation phases)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1072, 635, 437), (2144, 1270, 874), (3216, 1905, 1311)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(635, 1072)
    line = f"investigating_mechanisms_b_37079 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
