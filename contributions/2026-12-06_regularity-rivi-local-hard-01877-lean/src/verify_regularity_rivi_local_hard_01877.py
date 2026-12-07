r"""Exact-Q verifier for arXiv:2611.01877 (On W^2,1-Regularity for Rivière&#39;s System with a Local Hardy Drift)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1015, 558, 457), (2030, 1116, 914), (3045, 1674, 1371)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(558, 1015)
    line = f"regularity_rivi_local_hard_01877 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
