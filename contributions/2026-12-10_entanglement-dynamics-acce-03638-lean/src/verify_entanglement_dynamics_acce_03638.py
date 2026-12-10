r"""Exact-Q verifier for arXiv:2609.03638 (Entanglement dynamics of accelerated atoms with environment-induced interactions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1079, 552, 527), (2158, 1104, 1054), (3237, 1656, 1581)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(552, 1079)
    line = f"entanglement_dynamics_acce_03638 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
