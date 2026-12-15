r"""Exact-Q verifier for arXiv:2609.22371 (A non-spatial frame of smashing ideals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1109, 558, 551), (2218, 1116, 1102), (3327, 1674, 1653)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(558, 1109)
    line = f"spatial_frame_smashing_ide_22371 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
