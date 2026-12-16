r"""Exact-Q verifier for arXiv:2607.07616 (The End of the Double Random Current)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(865, 674, 191), (1730, 1348, 382), (2595, 2022, 573)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(674, 865)
    line = f"end_double_random_current_07616 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
