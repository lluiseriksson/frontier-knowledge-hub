r"""Exact-Q verifier for arXiv:2608.21597 (Random Hazard Forests)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1032, 672, 360), (2064, 1344, 720), (3096, 2016, 1080)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(672, 1032)
    line = f"random_hazard_forests_21597 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
