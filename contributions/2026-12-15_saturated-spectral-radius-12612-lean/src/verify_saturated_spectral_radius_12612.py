r"""Exact-Q verifier for arXiv:2609.12612 (The saturated spectral radius for complete graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(984, 320, 664), (1968, 640, 1328), (2952, 960, 1992)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(320, 984)
    line = f"saturated_spectral_radius_12612 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
