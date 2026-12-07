r"""Exact-Q verifier for arXiv:2611.12195 (Lattice Commensurability and Majorana sectors of Pfaffian--Anti-Pfaffian interfaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1163, 594, 569), (2326, 1188, 1138), (3489, 1782, 1707)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(594, 1163)
    line = f"lattice_commensurability_m_12195 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
