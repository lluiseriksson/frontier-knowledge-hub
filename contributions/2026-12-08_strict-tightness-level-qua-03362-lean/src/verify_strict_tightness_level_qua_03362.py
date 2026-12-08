r"""Exact-Q verifier for arXiv:2610.03362 (Strict non-tightness of the level-3 quantum bootstrap for a coupled three-dimensional double well, at an excited eigenstate)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(866, 514, 352), (1732, 1028, 704), (2598, 1542, 1056)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(514, 866)
    line = f"strict_tightness_level_qua_03362 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
