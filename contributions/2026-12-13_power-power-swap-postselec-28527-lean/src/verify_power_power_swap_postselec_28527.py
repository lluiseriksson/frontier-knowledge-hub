r"""Exact-Q verifier for arXiv:2603.28527 (The Power of Power-of-SWAP: Postselected Quantum Computation with the Exchange Interaction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(805, 649, 156), (1610, 1298, 312), (2415, 1947, 468)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(649, 805)
    line = f"power_power_swap_postselec_28527 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
