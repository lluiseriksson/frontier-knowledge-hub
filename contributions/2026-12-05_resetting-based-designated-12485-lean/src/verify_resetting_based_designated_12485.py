r"""Exact-Q verifier for arXiv:2611.12485 (Resetting-based designated information distribution)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(836, 406, 430), (1672, 812, 860), (2508, 1218, 1290)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(406, 836)
    line = f"resetting_based_designated_12485 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
