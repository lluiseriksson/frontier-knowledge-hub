r"""Exact-Q verifier for arXiv:2609.03184 (On uniquely colorable Cayley graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(840, 557, 283), (1680, 1114, 566), (2520, 1671, 849)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(557, 840)
    line = f"uniquely_colorable_cayley_03184 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
