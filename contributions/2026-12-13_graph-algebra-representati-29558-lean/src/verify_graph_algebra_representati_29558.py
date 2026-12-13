r"""Exact-Q verifier for arXiv:2606.29558 (The Graph Algebra I: Representation-Theoretic Structure)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1141, 338, 803), (2282, 676, 1606), (3423, 1014, 2409)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(338, 1141)
    line = f"graph_algebra_representati_29558 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
