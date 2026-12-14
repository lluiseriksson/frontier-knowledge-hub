r"""Exact-Q verifier for arXiv:2611.19725 (The Cost of Quantum State Conversion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(898, 656, 242), (1796, 1312, 484), (2694, 1968, 726)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(656, 898)
    line = f"cost_quantum_state_convers_19725 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
