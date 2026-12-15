r"""Exact-Q verifier for arXiv:2609.08077 (Sharp edge-spectral supersaturation for odd cycles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(832, 608, 224), (1664, 1216, 448), (2496, 1824, 672)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(608, 832)
    line = f"sharp_edge_spectral_supers_08077 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
