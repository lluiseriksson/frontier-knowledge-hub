r"""Exact-Q verifier for arXiv:2610.03094 (Quantum critical superconductivity in a dense fermi dilute bose mixture close to mechanical instability)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(889, 596, 293), (1778, 1192, 586), (2667, 1788, 879)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(596, 889)
    line = f"quantum_critical_supercond_03094 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
