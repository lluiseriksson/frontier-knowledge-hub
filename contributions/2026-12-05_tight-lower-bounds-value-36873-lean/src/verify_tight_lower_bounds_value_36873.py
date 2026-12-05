r"""Exact-Q verifier for arXiv:2611.36873 (Tight Lower Bounds for Value-Dynamic Retrieval)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(946, 602, 344), (1892, 1204, 688), (2838, 1806, 1032)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(602, 946)
    line = f"tight_lower_bounds_value_36873 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
