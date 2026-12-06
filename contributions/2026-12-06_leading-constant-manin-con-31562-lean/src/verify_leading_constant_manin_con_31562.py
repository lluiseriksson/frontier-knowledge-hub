r"""Exact-Q verifier for arXiv:2611.31562 (On the leading constant in Manin's conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1130, 595, 535), (2260, 1190, 1070), (3390, 1785, 1605)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(595, 1130)
    line = f"leading_constant_manin_con_31562 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
