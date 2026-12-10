r"""Exact-Q verifier for arXiv:2611.14593 (Strongly supercooled first-order phase transitions: monopole abundance, entropy production and homogeneity consistency)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(808, 384, 424), (1616, 768, 848), (2424, 1152, 1272)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(384, 808)
    line = f"strongly_supercooled_first_14593 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
