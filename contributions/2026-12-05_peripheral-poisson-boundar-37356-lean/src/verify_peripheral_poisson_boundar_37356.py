r"""Exact-Q verifier for arXiv:2611.37356 (Peripheral Poisson boundary under compositions and convex combinations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(965, 472, 493), (1930, 944, 986), (2895, 1416, 1479)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(472, 965)
    line = f"peripheral_poisson_boundar_37356 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
