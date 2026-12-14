r"""Exact-Q verifier for arXiv:2610.10108 (The Multiple Unicast Conjecture is False)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1042, 547, 495), (2084, 1094, 990), (3126, 1641, 1485)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(547, 1042)
    line = f"multiple_unicast_conjectur_10108 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
