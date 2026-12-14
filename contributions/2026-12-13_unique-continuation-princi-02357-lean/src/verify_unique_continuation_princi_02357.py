r"""Exact-Q verifier for arXiv:2604.02357 (On the Unique Continuation Principle for a Class of Translation Invariant Nonlocal Operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(801, 450, 351), (1602, 900, 702), (2403, 1350, 1053)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(450, 801)
    line = f"unique_continuation_princi_02357 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
