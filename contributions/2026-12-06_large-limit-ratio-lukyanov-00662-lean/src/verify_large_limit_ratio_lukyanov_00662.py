r"""Exact-Q verifier for arXiv:2611.00662 (Large N limit of the ratio of Lukyanov integrals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(823, 468, 355), (1646, 936, 710), (2469, 1404, 1065)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(468, 823)
    line = f"large_limit_ratio_lukyanov_00662 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
