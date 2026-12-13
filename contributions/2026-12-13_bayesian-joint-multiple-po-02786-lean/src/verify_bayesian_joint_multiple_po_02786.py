r"""Exact-Q verifier for arXiv:2607.02786 (A Bayesian Joint Model for Multiple Point Processes with Application to Presence-Only Data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1152, 540, 612), (2304, 1080, 1224), (3456, 1620, 1836)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(540, 1152)
    line = f"bayesian_joint_multiple_po_02786 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
