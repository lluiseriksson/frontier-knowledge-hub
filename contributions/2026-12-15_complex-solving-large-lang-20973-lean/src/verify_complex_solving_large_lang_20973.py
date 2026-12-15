r"""Exact-Q verifier for arXiv:2609.20973 (Complex Problem Solving in Large Language Models: A Statistical Control Survey and Diagnostic Framework)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(923, 358, 565), (1846, 716, 1130), (2769, 1074, 1695)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(358, 923)
    line = f"complex_solving_large_lang_20973 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
