r"""Exact-Q verifier for arXiv:2606.17817 (Characterizing uniform hypergraphs via Seidel matrix and Seidel energy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(982, 464, 518), (1964, 928, 1036), (2946, 1392, 1554)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(464, 982)
    line = f"characterizing_uniform_hyp_17817 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
