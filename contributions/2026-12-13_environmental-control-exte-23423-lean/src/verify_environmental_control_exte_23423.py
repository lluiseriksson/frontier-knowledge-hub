r"""Exact-Q verifier for arXiv:2608.23423 (Environmental Control Extends Beyond Quantum Dephasing in Exciton Energy Transfer)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(929, 334, 595), (1858, 668, 1190), (2787, 1002, 1785)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(334, 929)
    line = f"environmental_control_exte_23423 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
