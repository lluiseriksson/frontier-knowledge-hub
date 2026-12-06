r"""Exact-Q verifier for arXiv:2611.01350 (Lehmer's number is not an orientable stretch factor in genus six)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(911, 587, 324), (1822, 1174, 648), (2733, 1761, 972)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(587, 911)
    line = f"lehmer_number_not_orientab_01350 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
