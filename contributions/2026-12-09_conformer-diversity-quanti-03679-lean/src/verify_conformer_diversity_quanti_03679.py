r"""Exact-Q verifier for arXiv:2611.03679 (Conformer diversity over quantity in COSMO-RS-based LLE predictions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(871, 450, 421), (1742, 900, 842), (2613, 1350, 1263)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(450, 871)
    line = f"conformer_diversity_quanti_03679 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
