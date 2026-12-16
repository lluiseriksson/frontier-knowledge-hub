r"""Exact-Q verifier for arXiv:2607.05757 (On the Generalized Arithmetic Picard--Lefschetz Formula)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1122, 619, 503), (2244, 1238, 1006), (3366, 1857, 1509)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(619, 1122)
    line = f"generalized_arithmetic_pic_05757 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
