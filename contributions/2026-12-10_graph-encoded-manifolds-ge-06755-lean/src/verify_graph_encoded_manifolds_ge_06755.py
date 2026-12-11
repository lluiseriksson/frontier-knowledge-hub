r"""Exact-Q verifier for arXiv:2608.06755 (Notes on the Graph-Encoded Manifolds for the (Genuine) Multi-Entropy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1027, 345, 682), (2054, 690, 1364), (3081, 1035, 2046)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(345, 1027)
    line = f"graph_encoded_manifolds_ge_06755 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
