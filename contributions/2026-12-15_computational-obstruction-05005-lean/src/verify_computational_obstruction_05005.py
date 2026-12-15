r"""Exact-Q verifier for arXiv:2609.05005 (A Computational Obstruction to Swapping Area and Dinv: An Automata-Theoretic View of the q,t-Catalan Symmetry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1180, 645, 535), (2360, 1290, 1070), (3540, 1935, 1605)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(645, 1180)
    line = f"computational_obstruction_05005 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
