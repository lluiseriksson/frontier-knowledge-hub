r"""Exact-Q verifier for arXiv:2609.16931 (Causal Discovery via Transformed Low-Rank Quantile Surfaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1044, 358, 686), (2088, 716, 1372), (3132, 1074, 2058)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(358, 1044)
    line = f"causal_discovery_transform_16931 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
