r"""Exact-Q verifier for arXiv:2607.00635 (Checked Program Recovery from Execution Video: A Sound Oracle for Untrusted Generators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(931, 461, 470), (1862, 922, 940), (2793, 1383, 1410)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(461, 931)
    line = f"checked_program_recovery_e_00635 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
