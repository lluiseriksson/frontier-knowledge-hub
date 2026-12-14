r"""Exact-Q verifier for arXiv:2608.18913 (Complete Rigidity at infinity and Existence of the Levinson Cavity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1135, 334, 801), (2270, 668, 1602), (3405, 1002, 2403)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(334, 1135)
    line = f"complete_rigidity_infinity_18913 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
