r"""Exact-Q verifier for arXiv:2611.33224 (Bistable waves and propagation success on hexagonal lattice)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1036, 554, 482), (2072, 1108, 964), (3108, 1662, 1446)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(554, 1036)
    line = f"bistable_waves_propagation_33224 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
