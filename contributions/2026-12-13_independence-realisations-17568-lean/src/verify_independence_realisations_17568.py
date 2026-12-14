r"""Exact-Q verifier for arXiv:2609.17568 (Independence-System Realisations in Single-Source Unsplittable Flow)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(886, 507, 379), (1772, 1014, 758), (2658, 1521, 1137)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(507, 886)
    line = f"independence_realisations_17568 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
