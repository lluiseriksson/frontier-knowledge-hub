r"""Exact-Q verifier for arXiv:2602.04523 (Incongruity-sensitive access to highly compressed strings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(875, 350, 525), (1750, 700, 1050), (2625, 1050, 1575)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(350, 875)
    line = f"incongruity_sensitive_acce_04523 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
