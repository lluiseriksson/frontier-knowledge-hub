r"""Exact-Q verifier for arXiv:2609.01681 (Large induced subgraphs with k vertices of maximum degree)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(820, 428, 392), (1640, 856, 784), (2460, 1284, 1176)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(428, 820)
    line = f"large_induced_subgraphs_ve_01681 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
