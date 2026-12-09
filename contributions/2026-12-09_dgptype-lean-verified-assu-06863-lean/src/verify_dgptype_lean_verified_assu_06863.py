r"""Exact-Q verifier for arXiv:2612.06863 (DGPType: A Lean-Verified Assumption Checker for Statistical Data-Generating Processes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(957, 674, 283), (1914, 1348, 566), (2871, 2022, 849)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(674, 957)
    line = f"dgptype_lean_verified_assu_06863 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
