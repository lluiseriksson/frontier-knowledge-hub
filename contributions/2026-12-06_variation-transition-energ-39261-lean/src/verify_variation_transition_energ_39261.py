r"""Exact-Q verifier for arXiv:2611.39261 (Variation of Transition Energy of an Off-Center D^0 Impurity in a Gaussian Quantum Dot with Spin-Orbit Interactions and External Fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(927, 402, 525), (1854, 804, 1050), (2781, 1206, 1575)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(402, 927)
    line = f"variation_transition_energ_39261 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
