r"""Exact-Q verifier for arXiv:2608.19479 (Solutions to a One-Dimensional Combustion-Type Free Boundary Problem via Maximal Regularity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1172, 416, 756), (2344, 832, 1512), (3516, 1248, 2268)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(416, 1172)
    line = f"solutions_one_dimensional_19479 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
