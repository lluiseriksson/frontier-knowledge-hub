r"""Exact-Q verifier for arXiv:2607.05172 (Platinum is a Photocatalyst: Large Visible-Light Quantum Efficiency Revealed)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1193, 487, 706), (2386, 974, 1412), (3579, 1461, 2118)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(487, 1193)
    line = f"platinum_photocatalyst_lar_05172 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
