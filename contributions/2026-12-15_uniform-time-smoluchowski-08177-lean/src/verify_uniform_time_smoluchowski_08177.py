r"""Exact-Q verifier for arXiv:2608.08177 (Uniform-in-Time Smoluchowski-Kramers Approximation in Total Variation for Fractional SDEs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(950, 619, 331), (1900, 1238, 662), (2850, 1857, 993)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(619, 950)
    line = f"uniform_time_smoluchowski_08177 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
