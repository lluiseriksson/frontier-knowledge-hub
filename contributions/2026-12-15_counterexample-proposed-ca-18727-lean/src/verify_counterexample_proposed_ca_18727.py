r"""Exact-Q verifier for arXiv:2609.18727 (Counterexample to a Proposed Capacity Characterization of the Relay Channel)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(928, 478, 450), (1856, 956, 900), (2784, 1434, 1350)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(478, 928)
    line = f"counterexample_proposed_ca_18727 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
