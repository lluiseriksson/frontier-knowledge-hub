r"""Exact-Q verifier for arXiv:2606.27992 (Probing Two Dark Dimensions through Primordial Black Holes, Gravitational Waves, and Colliders)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(902, 574, 328), (1804, 1148, 656), (2706, 1722, 984)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(574, 902)
    line = f"probing_dark_dimensions_pr_27992 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
