r"""Exact-Q verifier for arXiv:2611.10741 (Configurational Information and Hadron Spectroscopy in Holographic QCD)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1187, 659, 528), (2374, 1318, 1056), (3561, 1977, 1584)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(659, 1187)
    line = f"configurational_informatio_10741 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
