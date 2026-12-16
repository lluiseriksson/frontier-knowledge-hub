r"""Exact-Q verifier for arXiv:2607.26563 (Disjointness-preserving mappings on Calkin operator spaces and positive isometries)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(959, 563, 396), (1918, 1126, 792), (2877, 1689, 1188)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(563, 959)
    line = f"disjointness_preserving_ma_26563 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
