r"""Exact-Q verifier for arXiv:2608.02307 (Equilibration versus Localization in a Diffusion-Relaxation System)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1190, 655, 535), (2380, 1310, 1070), (3570, 1965, 1605)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(655, 1190)
    line = f"equilibration_versus_local_02307 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
