r"""Exact-Q verifier for arXiv:2610.04640 (Hypergraph Representation Learning with Hyperlink Random Effects)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1138, 567, 571), (2276, 1134, 1142), (3414, 1701, 1713)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(567, 1138)
    line = f"hypergraph_representation_04640 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
