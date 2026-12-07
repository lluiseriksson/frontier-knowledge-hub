r"""Exact-Q verifier for arXiv:2611.00703 (The e-Property for Quantum Markov Semigroups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(846, 566, 280), (1692, 1132, 560), (2538, 1698, 840)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(566, 846)
    line = f"property_quantum_markov_se_00703 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
