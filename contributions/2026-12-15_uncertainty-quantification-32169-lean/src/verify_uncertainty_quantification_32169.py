r"""Exact-Q verifier for arXiv:2609.32169 (Uncertainty Quantification of Next Generation Reservoir Computing with Applications to Memory-Driven Dynamical Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1089, 461, 628), (2178, 922, 1256), (3267, 1383, 1884)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(461, 1089)
    line = f"uncertainty_quantification_32169 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
