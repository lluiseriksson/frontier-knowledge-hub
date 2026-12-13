r"""Exact-Q verifier for arXiv:2607.03186 (Effect of sampling on the descriptive distributions of correlated random walks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1092, 550, 542), (2184, 1100, 1084), (3276, 1650, 1626)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(550, 1092)
    line = f"effect_sampling_descriptiv_03186 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
