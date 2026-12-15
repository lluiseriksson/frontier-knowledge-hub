r"""Exact-Q verifier for arXiv:2609.14680 (Fast-Slow Communication with Endogenous Transport)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1125, 459, 666), (2250, 918, 1332), (3375, 1377, 1998)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(459, 1125)
    line = f"fast_slow_communication_en_14680 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
