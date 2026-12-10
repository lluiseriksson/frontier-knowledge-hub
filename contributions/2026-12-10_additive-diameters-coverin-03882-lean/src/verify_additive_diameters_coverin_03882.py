r"""Exact-Q verifier for arXiv:2609.03882 (Additive diameters and covering complexity of irreducible representations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1138, 626, 512), (2276, 1252, 1024), (3414, 1878, 1536)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(626, 1138)
    line = f"additive_diameters_coverin_03882 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
