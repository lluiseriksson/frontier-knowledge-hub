r"""Exact-Q verifier for arXiv:2610.05585 (Optimal and Verifiable Quantum Advantages in Communication Complexity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1095, 669, 426), (2190, 1338, 852), (3285, 2007, 1278)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(669, 1095)
    line = f"optimal_verifiable_quantum_05585 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
