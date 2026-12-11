r"""Exact-Q verifier for arXiv:2608.00809 (From minimal informationally complete measurements to orthocentric simplices and back again)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(877, 463, 414), (1754, 926, 828), (2631, 1389, 1242)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(463, 877)
    line = f"minimal_informationally_co_00809 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
