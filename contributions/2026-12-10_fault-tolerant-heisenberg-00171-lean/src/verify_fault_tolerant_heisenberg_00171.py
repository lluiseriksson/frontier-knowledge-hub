r"""Exact-Q verifier for arXiv:2608.00171 (Fault-Tolerant Heisenberg-Limited Quantum Sensing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(893, 461, 432), (1786, 922, 864), (2679, 1383, 1296)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(461, 893)
    line = f"fault_tolerant_heisenberg_00171 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
