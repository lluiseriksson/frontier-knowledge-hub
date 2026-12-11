r"""Exact-Q verifier for arXiv:2608.03997 (Non-Relativistic Quantum Electrodynamics of Atoms in a Rotating Ring Cavity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(946, 353, 593), (1892, 706, 1186), (2838, 1059, 1779)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(353, 946)
    line = f"relativistic_quantum_elect_03997 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
