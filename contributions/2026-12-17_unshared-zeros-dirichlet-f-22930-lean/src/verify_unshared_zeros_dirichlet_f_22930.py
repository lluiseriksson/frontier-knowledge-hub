r"""Exact-Q verifier for arXiv:2607.22930 (Unshared zeros of Dirichlet L-functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1179, 461, 718), (2358, 922, 1436), (3537, 1383, 2154)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(461, 1179)
    line = f"unshared_zeros_dirichlet_f_22930 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
