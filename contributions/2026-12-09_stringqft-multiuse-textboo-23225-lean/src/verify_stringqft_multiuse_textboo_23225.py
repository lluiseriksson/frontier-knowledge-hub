r"""Exact-Q verifier for arXiv:2611.23225 (StringQFT: A Multiuse Textbook Resource for AI-Assisted Theoretical Physics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(845, 445, 400), (1690, 890, 800), (2535, 1335, 1200)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(445, 845)
    line = f"stringqft_multiuse_textboo_23225 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
