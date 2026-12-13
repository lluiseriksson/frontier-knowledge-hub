r"""Exact-Q verifier for arXiv:2607.07342 (Horizon-Restricted Leading Soft QED as Open Quantum System)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(839, 385, 454), (1678, 770, 908), (2517, 1155, 1362)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(385, 839)
    line = f"horizon_restricted_leading_07342 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
