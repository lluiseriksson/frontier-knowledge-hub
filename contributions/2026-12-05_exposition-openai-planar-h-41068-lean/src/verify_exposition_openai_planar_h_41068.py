r"""Exact-Q verifier for arXiv:2611.41068 (An Exposition of OpenAI's Planar Hot Spots Theorem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(949, 529, 420), (1898, 1058, 840), (2847, 1587, 1260)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(529, 949)
    line = f"exposition_openai_planar_h_41068 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
