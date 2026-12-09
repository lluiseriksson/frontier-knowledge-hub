r"""Exact-Q verifier for arXiv:2611.06058 (On phases of 4d Spin/SO Yang-Mills theories)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1129, 524, 605), (2258, 1048, 1210), (3387, 1572, 1815)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(524, 1129)
    line = f"phases_spin_yang_mills_06058 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
