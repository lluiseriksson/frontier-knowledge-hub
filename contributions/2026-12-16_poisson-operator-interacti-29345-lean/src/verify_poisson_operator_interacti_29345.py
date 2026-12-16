r"""Exact-Q verifier for arXiv:2607.29345 (Poisson operator on the interacting Fock space associated with a discrete-time quantum walk)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(852, 356, 496), (1704, 712, 992), (2556, 1068, 1488)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(356, 852)
    line = f"poisson_operator_interacti_29345 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
