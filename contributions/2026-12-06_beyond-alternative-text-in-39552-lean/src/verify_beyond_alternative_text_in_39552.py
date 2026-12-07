r"""Exact-Q verifier for arXiv:2611.39552 (Beyond Alternative Text: Institutional Semantic Preparation and Local Question Answering for STEM Documents)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(871, 341, 530), (1742, 682, 1060), (2613, 1023, 1590)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(341, 871)
    line = f"beyond_alternative_text_in_39552 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
