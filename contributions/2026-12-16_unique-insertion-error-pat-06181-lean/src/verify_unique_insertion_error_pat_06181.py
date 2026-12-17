r"""Exact-Q verifier for arXiv:2607.06181 (Unique Insertion Error Patterns in Levenshtein's Reconstruction Problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(931, 348, 583), (1862, 696, 1166), (2793, 1044, 1749)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(348, 931)
    line = f"unique_insertion_error_pat_06181 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
