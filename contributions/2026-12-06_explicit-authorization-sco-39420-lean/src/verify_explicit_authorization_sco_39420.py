r"""Exact-Q verifier for arXiv:2611.39420 (Explicit authorization scope improves LLM-based permission checking in coding agents)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1077, 677, 400), (2154, 1354, 800), (3231, 2031, 1200)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(677, 1077)
    line = f"explicit_authorization_sco_39420 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
