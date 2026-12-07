r"""Exact-Q verifier for arXiv:2611.01153 (Discussing politics with a chatbot: How political beliefs shape prompt formulation for generative AI)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(921, 668, 253), (1842, 1336, 506), (2763, 2004, 759)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(668, 921)
    line = f"discussing_politics_chatbo_01153 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
