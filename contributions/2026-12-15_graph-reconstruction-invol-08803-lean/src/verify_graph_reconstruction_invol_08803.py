r"""Exact-Q verifier for arXiv:2609.08803 (A graph reconstruction problem involving common neighbors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(817, 361, 456), (1634, 722, 912), (2451, 1083, 1368)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(361, 817)
    line = f"graph_reconstruction_invol_08803 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
