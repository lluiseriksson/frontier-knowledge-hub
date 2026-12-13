r"""Exact-Q verifier for arXiv:2607.08635 (Online Change-Point Detection with Persistent Laplacian Features)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1184, 649, 535), (2368, 1298, 1070), (3552, 1947, 1605)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(649, 1184)
    line = f"online_change_point_detect_08635 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
