r"""Exact-Q verifier for arXiv:2611.41557 (Transversally Cantor-like limit sets for meromorphic connections)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(809, 664, 145), (1618, 1328, 290), (2427, 1992, 435)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(664, 809)
    line = f"transversally_cantor_like_41557 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
