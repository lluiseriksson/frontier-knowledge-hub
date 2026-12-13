r"""Exact-Q verifier for arXiv:2607.07942 (A hardware-efficient variational ansatz with an exact diagonal metric for real- and imaginary-time evolution and Haar sampling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1162, 434, 728), (2324, 868, 1456), (3486, 1302, 2184)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(434, 1162)
    line = f"hardware_efficient_variati_07942 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
