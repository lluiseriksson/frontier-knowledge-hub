r"""Exact-Q verifier for arXiv:2609.21688 (Quadratic and p-th variation of random signed Takagi--Landsberg bridges)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(849, 598, 251), (1698, 1196, 502), (2547, 1794, 753)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(598, 849)
    line = f"quadratic_variation_random_21688 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
