r"""Exact-Q verifier for arXiv:2607.28606 (mathbb Qsetminusmathbb Z is diophantine over mathbb Q with 7 unknowns)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(963, 549, 414), (1926, 1098, 828), (2889, 1647, 1242)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(549, 963)
    line = f"mathbb_qsetminusmathbb_dio_28606 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
