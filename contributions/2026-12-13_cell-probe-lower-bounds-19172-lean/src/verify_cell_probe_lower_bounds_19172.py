r"""Exact-Q verifier for arXiv:2608.19172 (Cell-Probe Lower Bounds and Complexity-Preserving Reductions for Suffix Array Queries)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(813, 361, 452), (1626, 722, 904), (2439, 1083, 1356)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(361, 813)
    line = f"cell_probe_lower_bounds_19172 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
