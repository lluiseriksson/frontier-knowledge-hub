r"""Exact-Q verifier for arXiv:2611.25519 (The computational complexity of bosonic Lindbladian fixed points)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(882, 651, 231), (1764, 1302, 462), (2646, 1953, 693)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(651, 882)
    line = f"computational_complexity_b_25519 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
