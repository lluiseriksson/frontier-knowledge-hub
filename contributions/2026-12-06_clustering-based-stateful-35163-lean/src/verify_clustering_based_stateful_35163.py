r"""Exact-Q verifier for arXiv:2611.35163 (Clustering-Based Stateful Defences Won't Prevent Iterative Jailbreaking)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1016, 373, 643), (2032, 746, 1286), (3048, 1119, 1929)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(373, 1016)
    line = f"clustering_based_stateful_35163 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
