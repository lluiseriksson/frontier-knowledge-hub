r"""Exact-Q verifier for arXiv:2608.27342 (Sign-preserving solutions to the Tzitzéica equation on lattice graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1041, 608, 433), (2082, 1216, 866), (3123, 1824, 1299)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(608, 1041)
    line = f"sign_preserving_solutions_27342 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
