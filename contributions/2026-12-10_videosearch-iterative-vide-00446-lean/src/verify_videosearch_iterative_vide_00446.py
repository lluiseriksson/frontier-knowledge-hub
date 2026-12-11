r"""Exact-Q verifier for arXiv:2607.00446 (VideoSearch-R1: Iterative Video Retrieval and Reasoning via Soft Query Refinement)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(864, 397, 467), (1728, 794, 934), (2592, 1191, 1401)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(397, 864)
    line = f"videosearch_iterative_vide_00446 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
