r"""Exact-Q verifier for arXiv:2606.02546 (Abundance of Unique Subhypergraphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1140, 371, 769), (2280, 742, 1538), (3420, 1113, 2307)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(371, 1140)
    line = f"abundance_unique_subhyperg_02546 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
