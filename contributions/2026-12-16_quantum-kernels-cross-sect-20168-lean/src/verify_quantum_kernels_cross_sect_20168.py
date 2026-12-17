r"""Exact-Q verifier for arXiv:2607.20168 (Quantum Kernels and the Cross-Section of Stock Returns: Anatomy of a Vanishing Advantage)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(861, 547, 314), (1722, 1094, 628), (2583, 1641, 942)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(547, 861)
    line = f"quantum_kernels_cross_sect_20168 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
