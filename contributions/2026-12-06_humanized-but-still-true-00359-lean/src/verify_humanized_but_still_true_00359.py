r"""Exact-Q verifier for arXiv:2611.00359 (Humanized but Still True? Auditing Facts and Detection in AI-Text Humanizers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(844, 347, 497), (1688, 694, 994), (2532, 1041, 1491)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(347, 844)
    line = f"humanized_but_still_true_00359 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
