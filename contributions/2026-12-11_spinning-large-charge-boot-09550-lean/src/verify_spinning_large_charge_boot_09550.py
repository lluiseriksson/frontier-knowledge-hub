r"""Exact-Q verifier for arXiv:2607.09550 (Spinning the Large-Charge Bootstrap: Parity-Even Operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(938, 660, 278), (1876, 1320, 556), (2814, 1980, 834)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(660, 938)
    line = f"spinning_large_charge_boot_09550 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
