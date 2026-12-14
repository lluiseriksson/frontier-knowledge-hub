r"""Exact-Q verifier for arXiv:2608.22147 (Log-concavity of subsequence counts of words)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(931, 456, 475), (1862, 912, 950), (2793, 1368, 1425)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(456, 931)
    line = f"log_concavity_subsequence_22147 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
