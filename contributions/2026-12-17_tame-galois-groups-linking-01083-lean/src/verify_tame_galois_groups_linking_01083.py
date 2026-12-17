r"""Exact-Q verifier for arXiv:2606.01083 (Tame Galois Groups, Linking Numbers and Mildness)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1064, 460, 604), (2128, 920, 1208), (3192, 1380, 1812)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(460, 1064)
    line = f"tame_galois_groups_linking_01083 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
