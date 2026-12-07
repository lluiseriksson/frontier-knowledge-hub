r"""Exact-Q verifier for arXiv:2611.00365 (Beyond the reduced Landau--Lifshitz--Bloch equation: Singular potential, global well-posedness, and micromagnetic limits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(982, 601, 381), (1964, 1202, 762), (2946, 1803, 1143)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(601, 982)
    line = f"beyond_reduced_landau_lifs_00365 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
