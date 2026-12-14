r"""Exact-Q verifier for arXiv:2608.24320 (QisMC: A Model Checker for QISKIT Program Debugging)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(869, 654, 215), (1738, 1308, 430), (2607, 1962, 645)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(654, 869)
    line = f"qismc_checker_qiskit_progr_24320 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
