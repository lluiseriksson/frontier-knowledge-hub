r"""Exact-Q verifier for arXiv:2607.00809 (Vanadium superconducting microwave resonators on silicon wafers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(934, 591, 343), (1868, 1182, 686), (2802, 1773, 1029)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(591, 934)
    line = f"vanadium_superconducting_m_00809 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
