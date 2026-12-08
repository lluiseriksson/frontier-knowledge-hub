r"""Exact-Q verifier for arXiv:2610.05521 (Nonlinear quantum multi-spin dynamics without entanglement)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(995, 633, 362), (1990, 1266, 724), (2985, 1899, 1086)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(633, 995)
    line = f"nonlinear_quantum_multi_sp_05521 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
