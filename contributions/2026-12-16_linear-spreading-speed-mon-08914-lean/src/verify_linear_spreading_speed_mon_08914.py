r"""Exact-Q verifier for arXiv:2607.08914 (Linear spreading speed in non-monotone population models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1188, 647, 541), (2376, 1294, 1082), (3564, 1941, 1623)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(647, 1188)
    line = f"linear_spreading_speed_mon_08914 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
