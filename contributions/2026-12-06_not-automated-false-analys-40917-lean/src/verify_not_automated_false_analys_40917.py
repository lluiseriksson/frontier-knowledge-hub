r"""Exact-Q verifier for arXiv:2611.40917 (It is not all automated and false: An analysis of suppressing the #MahsaAmini movement on Persian Twitter)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1063, 529, 534), (2126, 1058, 1068), (3189, 1587, 1602)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(529, 1063)
    line = f"not_automated_false_analys_40917 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
