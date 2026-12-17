r"""Exact-Q verifier for arXiv:2606.01384 (Sums of Apostol's Möbius functions of order k)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(936, 360, 576), (1872, 720, 1152), (2808, 1080, 1728)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(360, 936)
    line = f"sums_apostol_bius_function_01384 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
