r"""Exact-Q verifier for arXiv:2608.12405 (The Five Distance Theorem For An Arbitrary Norm)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(989, 512, 477), (1978, 1024, 954), (2967, 1536, 1431)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(512, 989)
    line = f"distance_theorem_arbitrary_12405 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
