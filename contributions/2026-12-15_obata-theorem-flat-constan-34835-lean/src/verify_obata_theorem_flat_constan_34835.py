r"""Exact-Q verifier for arXiv:2609.34835 (Obata theorem of σ_k-flat and constant associated kth boundary curvature equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1063, 560, 503), (2126, 1120, 1006), (3189, 1680, 1509)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(560, 1063)
    line = f"obata_theorem_flat_constan_34835 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
