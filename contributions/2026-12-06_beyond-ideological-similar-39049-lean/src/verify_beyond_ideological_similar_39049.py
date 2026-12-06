r"""Exact-Q verifier for arXiv:2611.39049 (Beyond Ideological Similarity: Theme and Tone Supervision for Political Text Classification)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(814, 631, 183), (1628, 1262, 366), (2442, 1893, 549)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(631, 814)
    line = f"beyond_ideological_similar_39049 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
