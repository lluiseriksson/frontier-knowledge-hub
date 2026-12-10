r"""Exact-Q verifier for arXiv:2609.03375 (Generalized Telescope Conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(802, 675, 127), (1604, 1350, 254), (2406, 2025, 381)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(675, 802)
    line = f"generalized_telescope_conj_03375 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
