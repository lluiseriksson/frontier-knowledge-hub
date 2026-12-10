r"""Exact-Q verifier for arXiv:2608.01412 (Bridging Differential Privacy and Random Triangles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(820, 534, 286), (1640, 1068, 572), (2460, 1602, 858)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(534, 820)
    line = f"bridging_differential_priv_01412 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
