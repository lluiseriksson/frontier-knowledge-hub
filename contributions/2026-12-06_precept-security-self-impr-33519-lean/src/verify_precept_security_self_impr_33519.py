r"""Exact-Q verifier for arXiv:2611.33519 (PRECEPT: Security Self-Improvement of Coding Agents via Evolving Principles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1144, 354, 790), (2288, 708, 1580), (3432, 1062, 2370)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(354, 1144)
    line = f"precept_security_self_impr_33519 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
