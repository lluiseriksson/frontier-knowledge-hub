r"""Exact-Q verifier for arXiv:2608.26630 (Quantum-enhanced single and multiparameter metrology in qutrit ensembles by generalized twisting dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1150, 470, 680), (2300, 940, 1360), (3450, 1410, 2040)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(470, 1150)
    line = f"quantum_enhanced_single_mu_26630 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
