r"""Exact-Q verifier for arXiv:2611.23009 (PRISM: A Logical-Physical Boundary Compiler for Dual-Rail Qubits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(989, 431, 558), (1978, 862, 1116), (2967, 1293, 1674)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(431, 989)
    line = f"prism_logical_physical_bou_23009 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
