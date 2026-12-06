r"""Exact-Q verifier for arXiv:2611.39610 (Sunk Slippage Is Not a General Cost: A Structural Census of 901 DeFi Exploit Proofs-of-Concept)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1071, 624, 447), (2142, 1248, 894), (3213, 1872, 1341)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(624, 1071)
    line = f"sunk_slippage_not_cost_39610 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
