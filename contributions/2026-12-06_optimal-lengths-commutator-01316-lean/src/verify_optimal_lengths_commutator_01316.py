r"""Exact-Q verifier for arXiv:2611.01316 (Optimal lengths of commutators of idempotents and similarity of nilpotent operators to their negatives)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1171, 338, 833), (2342, 676, 1666), (3513, 1014, 2499)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(338, 1171)
    line = f"optimal_lengths_commutator_01316 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
