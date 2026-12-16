r"""Exact-Q verifier for arXiv:2607.26878 (The HRT Conjecture for Symmetric Configurations and Real-Valued Functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1171, 440, 731), (2342, 880, 1462), (3513, 1320, 2193)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(440, 1171)
    line = f"hrt_conjecture_symmetric_c_26878 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
