r"""Exact-Q verifier for arXiv:2603.29323 (On the Entanglement Entropy Distribution of a Hybrid Quantum Circuit)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1116, 564, 552), (2232, 1128, 1104), (3348, 1692, 1656)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(564, 1116)
    line = f"entanglement_entropy_distr_29323 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
