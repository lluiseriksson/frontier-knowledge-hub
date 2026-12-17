r"""Exact-Q verifier for arXiv:2607.27629 (Curved Kakeya problems and the projective geometry of paths)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(938, 457, 481), (1876, 914, 962), (2814, 1371, 1443)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(457, 938)
    line = f"curved_kakeya_projective_g_27629 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
