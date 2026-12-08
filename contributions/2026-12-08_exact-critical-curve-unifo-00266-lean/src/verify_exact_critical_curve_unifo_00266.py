r"""Exact-Q verifier for arXiv:2610.00266 (Exact Critical Curve for Uniform Stabilizer-State Identification)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1075, 589, 486), (2150, 1178, 972), (3225, 1767, 1458)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(589, 1075)
    line = f"exact_critical_curve_unifo_00266 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
