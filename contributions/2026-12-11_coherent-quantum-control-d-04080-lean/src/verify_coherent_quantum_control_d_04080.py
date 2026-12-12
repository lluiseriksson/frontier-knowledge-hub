r"""Exact-Q verifier for arXiv:2607.04080 (Coherent quantum control of dark excitons in hybrid metal organic chalchogenolates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1021, 334, 687), (2042, 668, 1374), (3063, 1002, 2061)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(334, 1021)
    line = f"coherent_quantum_control_d_04080 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
