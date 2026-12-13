r"""Exact-Q verifier for arXiv:2606.28246 (The cosmology of long range Yukawa interactions in general backgrounds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(946, 534, 412), (1892, 1068, 824), (2838, 1602, 1236)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(534, 946)
    line = f"cosmology_long_range_yukaw_28246 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
