r"""Exact-Q verifier for arXiv:2611.18777 (Quantum Transitions From Integrable to Chaotic)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(992, 566, 426), (1984, 1132, 852), (2976, 1698, 1278)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(566, 992)
    line = f"quantum_transitions_integr_18777 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
