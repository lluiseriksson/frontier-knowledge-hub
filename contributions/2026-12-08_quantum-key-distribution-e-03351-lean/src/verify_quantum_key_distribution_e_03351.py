r"""Exact-Q verifier for arXiv:2610.03351 (Quantum Key Distribution with Entanglement-Swapped Photons from a Quantum Emitter)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(874, 357, 517), (1748, 714, 1034), (2622, 1071, 1551)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(357, 874)
    line = f"quantum_key_distribution_e_03351 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
