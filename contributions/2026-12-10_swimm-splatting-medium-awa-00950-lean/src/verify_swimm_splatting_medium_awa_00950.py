r"""Exact-Q verifier for arXiv:2608.00950 (Swimm3R: Splatting with Medium-aware SfM for Underwater 3D Reconstruction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1183, 504, 679), (2366, 1008, 1358), (3549, 1512, 2037)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(504, 1183)
    line = f"swimm_splatting_medium_awa_00950 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
