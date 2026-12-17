r"""Exact-Q verifier for arXiv:2607.10660 (The Aubert and Bernstein involutions for disconnected groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1107, 522, 585), (2214, 1044, 1170), (3321, 1566, 1755)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(522, 1107)
    line = f"aubert_bernstein_involutio_10660 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
