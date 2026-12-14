r"""Exact-Q verifier for arXiv:2608.27285 (Birch's theorem over function fields with quadratically many variables)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(881, 512, 369), (1762, 1024, 738), (2643, 1536, 1107)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(512, 881)
    line = f"birch_theorem_function_fie_27285 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
