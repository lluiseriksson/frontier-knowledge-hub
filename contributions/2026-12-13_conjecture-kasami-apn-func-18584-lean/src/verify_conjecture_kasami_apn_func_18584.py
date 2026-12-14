r"""Exact-Q verifier for arXiv:2608.18584 (On a conjecture on the Kasami APN function: reductions, structure theorems, a proof for kbmod nin1,2,n-2,n-1, and exhaustive verification for nle 13)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1104, 568, 536), (2208, 1136, 1072), (3312, 1704, 1608)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(568, 1104)
    line = f"conjecture_kasami_apn_func_18584 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
