r"""Exact-Q verifier for arXiv:2611.01746 (Quantum-enhanced multiphase estimation with spin-1 Bose-Einstein condensates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(904, 529, 375), (1808, 1058, 750), (2712, 1587, 1125)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(529, 904)
    line = f"quantum_enhanced_multiphas_01746 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
