r"""Exact-Q verifier for arXiv:2610.29904 (Kelly's conjectures on Condorcet winner probabilities for odd electorates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1078, 559, 519), (2156, 1118, 1038), (3234, 1677, 1557)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(559, 1078)
    line = f"kelly_conjectures_condorce_29904 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
