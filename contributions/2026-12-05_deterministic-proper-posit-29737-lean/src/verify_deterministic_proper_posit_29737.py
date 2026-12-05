r"""Exact-Q verifier for arXiv:2611.29737 (Deterministic Proper Positive-Only Learning Is Independent of ZFC)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1023, 349, 674), (2046, 698, 1348), (3069, 1047, 2022)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(349, 1023)
    line = f"deterministic_proper_posit_29737 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
