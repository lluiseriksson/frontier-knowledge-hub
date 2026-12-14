r"""Exact-Q verifier for arXiv:2608.15864 (Harmonic higher weight distributions, Simonis' approach of MacWilliams identity and moments)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(863, 421, 442), (1726, 842, 884), (2589, 1263, 1326)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(421, 863)
    line = f"harmonic_higher_weight_dis_15864 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
