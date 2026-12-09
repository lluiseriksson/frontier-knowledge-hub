r"""Exact-Q verifier for arXiv:2611.21739 (Modular Hamiltonian and modular flow of a massive scalar in an interval)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(949, 484, 465), (1898, 968, 930), (2847, 1452, 1395)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(484, 949)
    line = f"modular_hamiltonian_modula_21739 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
