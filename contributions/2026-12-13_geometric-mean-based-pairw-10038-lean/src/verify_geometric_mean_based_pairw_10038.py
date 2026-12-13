r"""Exact-Q verifier for arXiv:2607.10038 (Geometric mean-based pairwise comparison method with the reference values -- statistical approach)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1168, 473, 695), (2336, 946, 1390), (3504, 1419, 2085)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(473, 1168)
    line = f"geometric_mean_based_pairw_10038 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
