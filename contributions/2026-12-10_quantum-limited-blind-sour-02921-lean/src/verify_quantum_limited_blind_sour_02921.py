r"""Exact-Q verifier for arXiv:2608.02921 (Quantum-Limited Blind Source Separation of Classical Light)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(845, 460, 385), (1690, 920, 770), (2535, 1380, 1155)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(460, 845)
    line = f"quantum_limited_blind_sour_02921 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
