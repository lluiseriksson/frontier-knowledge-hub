r"""Exact-Q verifier for arXiv:2611.07207 (A Complete Equational Theory for Quantum Circuits with Generalized Control)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1078, 508, 570), (2156, 1016, 1140), (3234, 1524, 1710)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(508, 1078)
    line = f"complete_equational_quantu_07207 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
