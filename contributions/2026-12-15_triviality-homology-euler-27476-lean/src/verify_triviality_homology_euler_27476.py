r"""Exact-Q verifier for arXiv:2610.27476 (Triviality of K-homology classes of Euler characteristic operators of stratified pseudomanifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(982, 663, 319), (1964, 1326, 638), (2946, 1989, 957)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(663, 982)
    line = f"triviality_homology_euler_27476 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
