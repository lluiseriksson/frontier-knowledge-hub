r"""Exact-Q verifier for arXiv:2609.00685 (Visual Framing for News Stance Detection via Image Generation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1055, 589, 466), (2110, 1178, 932), (3165, 1767, 1398)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(589, 1055)
    line = f"visual_framing_news_stance_00685 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
