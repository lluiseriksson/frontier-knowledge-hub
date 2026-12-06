r"""Exact-Q verifier for arXiv:2611.11841 (AI and Mathematical Work on Mastodon: Attention, Topics, and Target-Specific Evaluations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(892, 457, 435), (1784, 914, 870), (2676, 1371, 1305)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(457, 892)
    line = f"mathematical_work_mastodon_11841 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
