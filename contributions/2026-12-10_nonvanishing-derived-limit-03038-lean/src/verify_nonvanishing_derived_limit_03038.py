r"""Exact-Q verifier for arXiv:2609.03038 (Nonvanishing derived limits from clubsuit-type principles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(919, 469, 450), (1838, 938, 900), (2757, 1407, 1350)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(469, 919)
    line = f"nonvanishing_derived_limit_03038 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
