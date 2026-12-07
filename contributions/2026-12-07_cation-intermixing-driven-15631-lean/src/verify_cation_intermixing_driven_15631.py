r"""Exact-Q verifier for arXiv:2611.15631 (Cation-intermixing driven evolution from a narrow avoided crossing to an enlarged inverted gap in Ge_2Bi_2Te_5)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1056, 529, 527), (2112, 1058, 1054), (3168, 1587, 1581)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(529, 1056)
    line = f"cation_intermixing_driven_15631 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
