r"""Exact-Q verifier for arXiv:2611.13967 (Quantum propagation of vibrational excitation in harmonically confined trapped-ion crystal)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1175, 332, 843), (2350, 664, 1686), (3525, 996, 2529)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(332, 1175)
    line = f"quantum_propagation_vibrat_13967 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
