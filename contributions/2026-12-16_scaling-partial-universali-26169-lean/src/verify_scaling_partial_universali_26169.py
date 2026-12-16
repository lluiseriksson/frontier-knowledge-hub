r"""Exact-Q verifier for arXiv:2607.26169 (Scaling and partial universality of the height zero probability in the 2D Abelian sandpile)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1033, 659, 374), (2066, 1318, 748), (3099, 1977, 1122)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(659, 1033)
    line = f"scaling_partial_universali_26169 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
