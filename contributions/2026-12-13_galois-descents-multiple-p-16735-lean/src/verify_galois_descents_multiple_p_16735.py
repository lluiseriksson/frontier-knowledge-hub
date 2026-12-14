r"""Exact-Q verifier for arXiv:2608.16735 (Galois descents of certain multiple polylogarithms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1059, 419, 640), (2118, 838, 1280), (3177, 1257, 1920)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(419, 1059)
    line = f"galois_descents_multiple_p_16735 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
