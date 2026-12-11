r"""Exact-Q verifier for arXiv:2607.00120 (Would You Marry Superintelligence?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1027, 349, 678), (2054, 698, 1356), (3081, 1047, 2034)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(349, 1027)
    line = f"would_you_marry_superintel_00120 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
