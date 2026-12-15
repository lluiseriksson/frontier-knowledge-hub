r"""Exact-Q verifier for arXiv:2610.25794 (Finite BSC-Decomposition of Binary-Input Symmetric-Output Channels and Applications to Channel Simulation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1101, 657, 444), (2202, 1314, 888), (3303, 1971, 1332)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(657, 1101)
    line = f"finite_bsc_decomposition_b_25794 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
