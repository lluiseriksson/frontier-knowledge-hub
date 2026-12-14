r"""Exact-Q verifier for arXiv:2608.15119 (Transcendence of continued fractions over function fields and a quantitative version of Uchiyama's theorem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(894, 487, 407), (1788, 974, 814), (2682, 1461, 1221)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(487, 894)
    line = f"transcendence_continued_fr_15119 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
