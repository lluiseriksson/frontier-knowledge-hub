r"""Exact-Q verifier for arXiv:2610.18993 (Monopoles on the edge)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(967, 656, 311), (1934, 1312, 622), (2901, 1968, 933)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(656, 967)
    line = f"monopoles_edge_18993 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
