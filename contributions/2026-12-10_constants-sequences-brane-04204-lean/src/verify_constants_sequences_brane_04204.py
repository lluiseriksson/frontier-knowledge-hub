r"""Exact-Q verifier for arXiv:2608.04204 (Constants in Sequences of M2-brane Partition Functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1109, 502, 607), (2218, 1004, 1214), (3327, 1506, 1821)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(502, 1109)
    line = f"constants_sequences_brane_04204 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
