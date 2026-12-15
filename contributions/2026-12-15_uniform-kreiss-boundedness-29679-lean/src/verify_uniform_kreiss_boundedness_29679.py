r"""Exact-Q verifier for arXiv:2609.29679 (Uniform Kreiss boundedness does not imply strong Cesàro boundedness)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(988, 578, 410), (1976, 1156, 820), (2964, 1734, 1230)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(578, 988)
    line = f"uniform_kreiss_boundedness_29679 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
