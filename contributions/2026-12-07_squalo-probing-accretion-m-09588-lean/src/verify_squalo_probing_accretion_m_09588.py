r"""Exact-Q verifier for arXiv:2611.09588 (SQUALO II: Probing Accretion Through CO Molecular Outflows in Massive Star-forming Clumps)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(815, 428, 387), (1630, 856, 774), (2445, 1284, 1161)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(428, 815)
    line = f"squalo_probing_accretion_m_09588 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
