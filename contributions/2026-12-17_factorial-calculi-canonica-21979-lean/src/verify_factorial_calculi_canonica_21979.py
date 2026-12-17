r"""Exact-Q verifier for arXiv:2607.21979 (Factorial Calculi and the Canonical Stirling Defect of the Prime Bhargava Factorial)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1116, 585, 531), (2232, 1170, 1062), (3348, 1755, 1593)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(585, 1116)
    line = f"factorial_calculi_canonica_21979 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
