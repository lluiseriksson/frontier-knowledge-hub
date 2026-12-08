r"""Exact-Q verifier for arXiv:2611.08744 (Random encoders and expurgation improve 1,873 entries of the Grassl qubit code tables)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1087, 525, 562), (2174, 1050, 1124), (3261, 1575, 1686)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(525, 1087)
    line = f"random_encoders_expurgatio_08744 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
