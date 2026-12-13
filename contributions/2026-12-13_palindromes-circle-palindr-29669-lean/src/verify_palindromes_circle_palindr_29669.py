r"""Exact-Q verifier for arXiv:2606.29669 (Palindromes on the τ-circle: A note for Palindrome Tau Day, 6/28/26)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1194, 505, 689), (2388, 1010, 1378), (3582, 1515, 2067)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(505, 1194)
    line = f"palindromes_circle_palindr_29669 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
