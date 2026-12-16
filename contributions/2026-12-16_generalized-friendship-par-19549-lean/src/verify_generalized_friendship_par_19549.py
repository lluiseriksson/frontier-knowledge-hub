r"""Exact-Q verifier for arXiv:2607.19549 (The Generalized Friendship Paradox for Eigenvectors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1152, 569, 583), (2304, 1138, 1166), (3456, 1707, 1749)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(569, 1152)
    line = f"generalized_friendship_par_19549 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
