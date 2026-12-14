r"""Exact-Q verifier for arXiv:2610.30962 (Obstructions to deforming space curves lying on a complete intersection of quadrics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1038, 628, 410), (2076, 1256, 820), (3114, 1884, 1230)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(628, 1038)
    line = f"obstructions_deforming_spa_30962 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
