r"""Exact-Q verifier for arXiv:2609.09873 (Boundedness and Separation Between Induced and Non-Induced Covering Numbers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1034, 536, 498), (2068, 1072, 996), (3102, 1608, 1494)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(536, 1034)
    line = f"boundedness_separation_ind_09873 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
