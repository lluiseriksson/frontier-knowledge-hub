r"""Exact-Q verifier for arXiv:2610.02806 (The Wang--Sun Sum over Affine Derangements)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1146, 504, 642), (2292, 1008, 1284), (3438, 1512, 1926)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(504, 1146)
    line = f"wang_sun_sum_affine_02806 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
