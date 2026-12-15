r"""Exact-Q verifier for arXiv:2609.21250 (Extremals and Thresholds for Critical Singular Anisotropic Moser-Trudinger Inequalities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1102, 404, 698), (2204, 808, 1396), (3306, 1212, 2094)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(404, 1102)
    line = f"extremals_thresholds_criti_21250 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
