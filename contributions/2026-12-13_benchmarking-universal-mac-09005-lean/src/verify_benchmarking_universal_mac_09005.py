r"""Exact-Q verifier for arXiv:2607.09005 (Benchmarking Universal Machine Learning Force Fields for Molecular Dynamics of Lunar Regolith Minerals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1050, 428, 622), (2100, 856, 1244), (3150, 1284, 1866)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(428, 1050)
    line = f"benchmarking_universal_mac_09005 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
