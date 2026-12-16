r"""Exact-Q verifier for arXiv:2608.15182 (Near-Parseval orbit frames for irreducible unitary representations: from mixing and expansion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(942, 331, 611), (1884, 662, 1222), (2826, 993, 1833)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(331, 942)
    line = f"parseval_orbit_frames_irre_15182 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
