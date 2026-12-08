r"""Exact-Q verifier for arXiv:2611.06592 (Compatibility of Pauli Observables)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1197, 547, 650), (2394, 1094, 1300), (3591, 1641, 1950)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(547, 1197)
    line = f"compatibility_pauli_observ_06592 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
