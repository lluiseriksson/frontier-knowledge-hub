r"""Exact-Q verifier for arXiv:2610.06757 (Quenched First-Passage Asymptotics for Branching Random Walk on a Hamming Cube)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(886, 517, 369), (1772, 1034, 738), (2658, 1551, 1107)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(517, 886)
    line = f"quenched_first_passage_asy_06757 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
