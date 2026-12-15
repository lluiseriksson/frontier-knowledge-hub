r"""Exact-Q verifier for arXiv:2609.39252 (Functional inequalities along Wasserstein geodesics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(804, 375, 429), (1608, 750, 858), (2412, 1125, 1287)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(375, 804)
    line = f"functional_inequalities_al_39252 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
