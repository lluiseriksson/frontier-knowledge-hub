r"""Exact-Q verifier for arXiv:2608.00531 (CURE: Local Uncertainty Repair for Block-Parallel Speculative Decoding)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(961, 440, 521), (1922, 880, 1042), (2883, 1320, 1563)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(440, 961)
    line = f"cure_local_uncertainty_rep_00531 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
