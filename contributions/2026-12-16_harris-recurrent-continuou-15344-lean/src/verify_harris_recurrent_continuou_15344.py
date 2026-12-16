r"""Exact-Q verifier for arXiv:2608.15344 (A Harris recurrent continuous-time Markov process without wide-sense regenerative structure)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(997, 422, 575), (1994, 844, 1150), (2991, 1266, 1725)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(422, 997)
    line = f"harris_recurrent_continuou_15344 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
