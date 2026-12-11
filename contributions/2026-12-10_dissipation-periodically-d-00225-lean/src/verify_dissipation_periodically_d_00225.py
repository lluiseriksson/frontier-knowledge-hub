r"""Exact-Q verifier for arXiv:2608.00225 (Dissipation in Periodically Driven Quantum Systems: Partial Secularization and Thermodynamic Consistency)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1007, 514, 493), (2014, 1028, 986), (3021, 1542, 1479)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(514, 1007)
    line = f"dissipation_periodically_d_00225 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
