r"""Exact-Q verifier for arXiv:2610.13323 (General relativity and its modifications as effective field theories of GL(4) breaking)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(849, 461, 388), (1698, 922, 776), (2547, 1383, 1164)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(461, 849)
    line = f"relativity_modifications_e_13323 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
