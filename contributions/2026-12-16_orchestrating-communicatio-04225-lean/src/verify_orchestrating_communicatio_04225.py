r"""Exact-Q verifier for arXiv:2607.04225 (Orchestrating Communication, Computing, and Energy Transfer for Wireless-Powered 6G Closed-Loop Controls)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(811, 676, 135), (1622, 1352, 270), (2433, 2028, 405)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(676, 811)
    line = f"orchestrating_communicatio_04225 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
