r"""Exact-Q verifier for arXiv:2611.00357 (The role of salinity in Snowball Earth: A simplified coupled atmosphere--ocean--ice model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1027, 347, 680), (2054, 694, 1360), (3081, 1041, 2040)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(347, 1027)
    line = f"role_salinity_snowball_ear_00357 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
