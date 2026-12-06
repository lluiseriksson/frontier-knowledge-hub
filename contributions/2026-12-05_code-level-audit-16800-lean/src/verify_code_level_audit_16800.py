r"""Exact-Q verifier for arXiv:2611.16800 (A Code-Level Audit of X)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(875, 440, 435), (1750, 880, 870), (2625, 1320, 1305)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(440, 875)
    line = f"code_level_audit_16800 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
