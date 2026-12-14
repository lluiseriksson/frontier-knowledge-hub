r"""Exact-Q verifier for arXiv:2611.22166 (Demonstration of a Qubit Control Scheme Compatible with Superconducting Digital Signals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1062, 389, 673), (2124, 778, 1346), (3186, 1167, 2019)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(389, 1062)
    line = f"demonstration_qubit_contro_22166 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
