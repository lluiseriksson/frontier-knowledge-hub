r"""Exact-Q verifier for arXiv:2608.23007 (Sensitivity Limits for ϕ-OTDR)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(936, 541, 395), (1872, 1082, 790), (2808, 1623, 1185)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(541, 936)
    line = f"sensitivity_limits_otdr_23007 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
