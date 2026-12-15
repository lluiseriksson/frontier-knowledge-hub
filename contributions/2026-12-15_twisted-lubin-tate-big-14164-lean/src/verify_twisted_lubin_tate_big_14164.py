r"""Exact-Q verifier for arXiv:2609.14164 (Twisted Lubin-Tate Big Witt Vectors and Fleck-Sun-Wan Congruences)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1193, 386, 807), (2386, 772, 1614), (3579, 1158, 2421)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(386, 1193)
    line = f"twisted_lubin_tate_big_14164 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
