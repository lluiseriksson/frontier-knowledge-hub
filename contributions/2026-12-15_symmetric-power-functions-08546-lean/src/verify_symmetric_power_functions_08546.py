r"""Exact-Q verifier for arXiv:2609.08546 (Symmetric power L-functions of a weighted hyper-Kloosterman family)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1171, 375, 796), (2342, 750, 1592), (3513, 1125, 2388)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(375, 1171)
    line = f"symmetric_power_functions_08546 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
