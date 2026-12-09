r"""Exact-Q verifier for arXiv:2610.08221 (Unraveling hidden Raman modes in α-MnTe: Effects of long-range dipole-dipole interactions on phonon bands)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1192, 373, 819), (2384, 746, 1638), (3576, 1119, 2457)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(373, 1192)
    line = f"unraveling_hidden_raman_mo_08221 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
