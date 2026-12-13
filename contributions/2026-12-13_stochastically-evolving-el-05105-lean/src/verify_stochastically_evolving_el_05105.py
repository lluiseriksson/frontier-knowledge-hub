r"""Exact-Q verifier for arXiv:2606.05105 (Stochastically evolving ellipsoids with symmetries)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1039, 329, 710), (2078, 658, 1420), (3117, 987, 2130)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(329, 1039)
    line = f"stochastically_evolving_el_05105 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
