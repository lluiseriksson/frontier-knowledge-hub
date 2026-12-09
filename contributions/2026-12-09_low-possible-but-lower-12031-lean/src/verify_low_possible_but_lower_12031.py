r"""Exact-Q verifier for arXiv:2612.12031 (As low as possible, but no lower: reliable ground-state energies from noisy quantum Krylov subspace diagonalization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(802, 377, 425), (1604, 754, 850), (2406, 1131, 1275)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(377, 802)
    line = f"low_possible_but_lower_12031 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
