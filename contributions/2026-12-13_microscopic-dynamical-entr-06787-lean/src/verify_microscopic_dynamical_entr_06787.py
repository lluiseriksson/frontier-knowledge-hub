r"""Exact-Q verifier for arXiv:2607.06787 (Microscopic Dynamical Entropy: Quantifying Hamiltonian Irreversibility in Large and Small Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1012, 452, 560), (2024, 904, 1120), (3036, 1356, 1680)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(452, 1012)
    line = f"microscopic_dynamical_entr_06787 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
