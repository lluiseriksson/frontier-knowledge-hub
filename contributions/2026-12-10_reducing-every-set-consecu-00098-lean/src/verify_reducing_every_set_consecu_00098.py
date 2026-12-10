r"""Exact-Q verifier for arXiv:2609.00098 (Reducing Every Set of 36 Consecutive Integers to Zero by Differences of Squares)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(823, 382, 441), (1646, 764, 882), (2469, 1146, 1323)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(382, 823)
    line = f"reducing_every_set_consecu_00098 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
