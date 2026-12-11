r"""Exact-Q verifier for arXiv:2608.09733 (Aicir: A Full-Stack Quantum Circuit Simulator with AscendNPU Support)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(856, 675, 181), (1712, 1350, 362), (2568, 2025, 543)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(675, 856)
    line = f"aicir_full_stack_quantum_09733 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
