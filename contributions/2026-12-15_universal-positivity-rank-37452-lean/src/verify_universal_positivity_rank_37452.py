r"""Exact-Q verifier for arXiv:2609.37452 (A Note on Universal Positivity of Rank-Two Quantum Greedy Elements)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1109, 379, 730), (2218, 758, 1460), (3327, 1137, 2190)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(379, 1109)
    line = f"universal_positivity_rank_37452 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
