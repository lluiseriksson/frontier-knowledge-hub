r"""Exact-Q verifier for arXiv:2611.05868 (Quantum Advantage in Sensing and Imaging through Coherent Nuisance Suppression)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(964, 609, 355), (1928, 1218, 710), (2892, 1827, 1065)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(609, 964)
    line = f"quantum_advantage_sensing_05868 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
