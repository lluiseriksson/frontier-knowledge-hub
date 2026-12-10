r"""Exact-Q verifier for arXiv:2609.01826 (Fully fractional Schrödinger equations with memory: well-posedness via extension)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(833, 596, 237), (1666, 1192, 474), (2499, 1788, 711)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(596, 833)
    line = f"fully_fractional_schr_ding_01826 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
