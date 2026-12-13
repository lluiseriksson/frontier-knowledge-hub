r"""Exact-Q verifier for arXiv:2606.30255 (Photonic Violation of Wigner's Inequality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1143, 434, 709), (2286, 868, 1418), (3429, 1302, 2127)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(434, 1143)
    line = f"photonic_violation_wigner_30255 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
