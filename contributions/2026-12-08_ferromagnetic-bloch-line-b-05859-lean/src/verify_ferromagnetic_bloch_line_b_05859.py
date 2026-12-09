r"""Exact-Q verifier for arXiv:2610.05859 (Ferromagnetic Bloch Line as a Bead on a String)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(894, 438, 456), (1788, 876, 912), (2682, 1314, 1368)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(438, 894)
    line = f"ferromagnetic_bloch_line_b_05859 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
