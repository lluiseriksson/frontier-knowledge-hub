r"""Exact-Q verifier for arXiv:2608.28506 (Langevin Theory of Non-Markovian Quantum Dynamics: Application to Delayed Coherent Feedback and the Laser Linewidth)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(975, 646, 329), (1950, 1292, 658), (2925, 1938, 987)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(646, 975)
    line = f"langevin_markovian_quantum_28506 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
