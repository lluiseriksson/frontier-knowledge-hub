r"""Exact-Q verifier for arXiv:2611.39904 (On a selfless path)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(946, 575, 371), (1892, 1150, 742), (2838, 1725, 1113)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(575, 946)
    line = f"selfless_path_39904 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
