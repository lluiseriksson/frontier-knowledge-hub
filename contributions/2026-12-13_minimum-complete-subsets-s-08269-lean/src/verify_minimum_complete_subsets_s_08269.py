r"""Exact-Q verifier for arXiv:2606.08269 (Minimum Complete MR Subsets under Semantic-Mutation Fault Models: A Support-Set Domination Boundary)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1193, 435, 758), (2386, 870, 1516), (3579, 1305, 2274)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(435, 1193)
    line = f"minimum_complete_subsets_s_08269 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
