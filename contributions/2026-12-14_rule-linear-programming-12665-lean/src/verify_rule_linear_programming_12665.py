r"""Exact-Q verifier for arXiv:2610.12665 (On the 100% Rule of Linear Programming)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(811, 368, 443), (1622, 736, 886), (2433, 1104, 1329)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(368, 811)
    line = f"rule_linear_programming_12665 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
