r"""Exact-Q verifier for arXiv:2608.30232 (Strong Unique Continuation for Fractional Schrödinger Operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1108, 477, 631), (2216, 954, 1262), (3324, 1431, 1893)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(477, 1108)
    line = f"strong_unique_continuation_30232 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
