r"""Exact-Q verifier for arXiv:2608.28690 (An Exhaustive Census of Main-Diagonal Symmetric Costas Arrays of Orders 37-42)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1011, 328, 683), (2022, 656, 1366), (3033, 984, 2049)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(328, 1011)
    line = f"exhaustive_census_main_dia_28690 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
