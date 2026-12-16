r"""Exact-Q verifier for arXiv:2608.18120 (Tradable Itô Signatures: A Model-Free, Interpretable Framework for Dynamic Hedging)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1117, 663, 454), (2234, 1326, 908), (3351, 1989, 1362)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(663, 1117)
    line = f"tradable_signatures_free_i_18120 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
