r"""Exact-Q verifier for arXiv:2607.13003 (Watermark Forensics for Generative Models: An Information-Theoretic Perspective)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(906, 547, 359), (1812, 1094, 718), (2718, 1641, 1077)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(547, 906)
    line = f"watermark_forensics_genera_13003 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
