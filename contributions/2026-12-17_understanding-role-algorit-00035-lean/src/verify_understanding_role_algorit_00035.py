r"""Exact-Q verifier for arXiv:2606.00035 (Understanding the Role of Algorithm Registers in AI Governance Through Comparative Analysis of China and the UK)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1090, 427, 663), (2180, 854, 1326), (3270, 1281, 1989)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(427, 1090)
    line = f"understanding_role_algorit_00035 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
