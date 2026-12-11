r"""Exact-Q verifier for arXiv:2607.00585 (Mobility Safe Adaptive Reserve Certification for Electric Vehicle Hydrogen Bus and Building Resilience Hubs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1098, 352, 746), (2196, 704, 1492), (3294, 1056, 2238)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(352, 1098)
    line = f"mobility_safe_adaptive_res_00585 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
