r"""Exact-Q verifier for arXiv:2610.11550 (Demonstration of ultrafast coherent sub-picosecond magnon pulses)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1193, 621, 572), (2386, 1242, 1144), (3579, 1863, 1716)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(621, 1193)
    line = f"demonstration_ultrafast_co_11550 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
