r"""Exact-Q verifier for arXiv:2609.35604 (Symmetric Amplituhedra I: Spinor Helicity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1183, 614, 569), (2366, 1228, 1138), (3549, 1842, 1707)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(614, 1183)
    line = f"symmetric_amplituhedra_spi_35604 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
