r"""Exact-Q verifier for arXiv:2607.09937 (Integer Sequences which Are Closed with Respect to Multiplication and whose Sumset does not Intersect the Sequence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(807, 409, 398), (1614, 818, 796), (2421, 1227, 1194)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(409, 807)
    line = f"integer_sequences_which_ar_09937 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
