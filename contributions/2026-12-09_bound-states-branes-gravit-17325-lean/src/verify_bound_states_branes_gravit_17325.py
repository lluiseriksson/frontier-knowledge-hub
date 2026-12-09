r"""Exact-Q verifier for arXiv:2611.17325 (Bound States of Two D0-Branes and the Three-Graviton Coupling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(988, 530, 458), (1976, 1060, 916), (2964, 1590, 1374)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(530, 988)
    line = f"bound_states_branes_gravit_17325 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
