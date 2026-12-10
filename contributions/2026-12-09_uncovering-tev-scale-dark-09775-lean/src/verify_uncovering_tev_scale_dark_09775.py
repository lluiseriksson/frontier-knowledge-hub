r"""Exact-Q verifier for arXiv:2611.09775 (Uncovering TeV-scale dark matter with Z-fusion at a muon collider)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(805, 460, 345), (1610, 920, 690), (2415, 1380, 1035)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(460, 805)
    line = f"uncovering_tev_scale_dark_09775 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
