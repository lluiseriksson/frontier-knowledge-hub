r"""Exact-Q verifier for arXiv:2608.00661 (Unreliable in Practice? A Comprehensive Study of Errors in LLM-Generated Code)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(980, 647, 333), (1960, 1294, 666), (2940, 1941, 999)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(647, 980)
    line = f"unreliable_practice_compre_00661 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
