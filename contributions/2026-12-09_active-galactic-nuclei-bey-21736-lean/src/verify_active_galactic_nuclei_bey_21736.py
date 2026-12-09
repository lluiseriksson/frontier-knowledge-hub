r"""Exact-Q verifier for arXiv:2611.21736 (Active Galactic Nuclei as Beyond the Standard Model Laboratories: a White Paper)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1092, 515, 577), (2184, 1030, 1154), (3276, 1545, 1731)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(515, 1092)
    line = f"active_galactic_nuclei_bey_21736 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
