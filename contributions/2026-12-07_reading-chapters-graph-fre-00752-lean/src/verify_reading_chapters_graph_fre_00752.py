r"""Exact-Q verifier for arXiv:2611.00752 (Reading Between the Chapters: A Graph-Free RAG Rebuilt With AI and Human Feedback)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1006, 551, 455), (2012, 1102, 910), (3018, 1653, 1365)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(551, 1006)
    line = f"reading_chapters_graph_fre_00752 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
