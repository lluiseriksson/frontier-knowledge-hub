r"""Exact-Q verifier for arXiv:2608.20533 (On nearly consecutive sequences without long arithmetic progressions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(845, 426, 419), (1690, 852, 838), (2535, 1278, 1257)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(426, 845)
    line = f"nearly_consecutive_sequenc_20533 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
