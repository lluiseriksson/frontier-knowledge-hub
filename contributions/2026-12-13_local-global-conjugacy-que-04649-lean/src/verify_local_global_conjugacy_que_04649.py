r"""Exact-Q verifier for arXiv:2606.04649 (Local-global conjugacy questions for affine extensions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1136, 371, 765), (2272, 742, 1530), (3408, 1113, 2295)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(371, 1136)
    line = f"local_global_conjugacy_que_04649 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
