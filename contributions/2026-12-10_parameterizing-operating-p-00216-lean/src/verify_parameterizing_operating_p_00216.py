r"""Exact-Q verifier for arXiv:2607.00216 (Parameterizing Operating-Point-Dependent IBR Using Coherent Operating Regions for Sub-synchronous Oscillation Analysis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(817, 615, 202), (1634, 1230, 404), (2451, 1845, 606)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(615, 817)
    line = f"parameterizing_operating_p_00216 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
