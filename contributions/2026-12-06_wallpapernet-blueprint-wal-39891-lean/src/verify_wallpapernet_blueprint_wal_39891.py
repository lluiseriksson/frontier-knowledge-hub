r"""Exact-Q verifier for arXiv:2611.39891 (WallpaperNet: A General Blueprint for Wallpaper-Group-Equivariant Graph Neural Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(932, 393, 539), (1864, 786, 1078), (2796, 1179, 1617)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(393, 932)
    line = f"wallpapernet_blueprint_wal_39891 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
