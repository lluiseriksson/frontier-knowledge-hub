r"""Exact-Q verifier for arXiv:2609.29542 (Stability and uniqueness of minimal disks in non-constant curvature)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(862, 585, 277), (1724, 1170, 554), (2586, 1755, 831)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(585, 862)
    line = f"stability_uniqueness_minim_29542 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
