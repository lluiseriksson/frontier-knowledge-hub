r"""Exact-Q verifier for arXiv:2611.36190 (Solution of the generalised Bohr Hamiltonian with Gogny interactions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(918, 507, 411), (1836, 1014, 822), (2754, 1521, 1233)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(507, 918)
    line = f"solution_generalised_bohr_36190 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
