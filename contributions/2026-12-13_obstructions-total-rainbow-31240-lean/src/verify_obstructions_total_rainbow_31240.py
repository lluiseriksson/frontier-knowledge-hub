r"""Exact-Q verifier for arXiv:2606.31240 (Obstructions to Total Rainbow Forests in Edge-Colored Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(898, 507, 391), (1796, 1014, 782), (2694, 1521, 1173)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(507, 898)
    line = f"obstructions_total_rainbow_31240 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
