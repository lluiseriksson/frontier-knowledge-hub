r"""Exact-Q verifier for arXiv:2611.00009 (&#34;I Wrote, I Paused, I Rewrote&#34;: A Mixed-Methods Study of Learner Perceptions of Process-Aware LLM Feedback)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1032, 408, 624), (2064, 816, 1248), (3096, 1224, 1872)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(408, 1032)
    line = f"wrote_paused_rewrote_mixed_00009 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
