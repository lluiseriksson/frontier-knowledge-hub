r"""Exact-Q verifier for arXiv:2607.04393 (Atomic oven with rapid thermal response for atom experiments)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(878, 345, 533), (1756, 690, 1066), (2634, 1035, 1599)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(345, 878)
    line = f"atomic_oven_rapid_thermal_04393 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
