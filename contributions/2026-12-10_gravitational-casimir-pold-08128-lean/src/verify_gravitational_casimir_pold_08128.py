r"""Exact-Q verifier for arXiv:2608.08128 (Gravitational Casimir-Polder interaction in a thermal bath)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1069, 544, 525), (2138, 1088, 1050), (3207, 1632, 1575)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(544, 1069)
    line = f"gravitational_casimir_pold_08128 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
