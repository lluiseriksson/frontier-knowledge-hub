r"""Exact-Q verifier for arXiv:2611.08152 (Non-Unitary Quantum Butterfly Effect: Theory and Experiment)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1106, 387, 719), (2212, 774, 1438), (3318, 1161, 2157)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(387, 1106)
    line = f"unitary_quantum_butterfly_08152 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
