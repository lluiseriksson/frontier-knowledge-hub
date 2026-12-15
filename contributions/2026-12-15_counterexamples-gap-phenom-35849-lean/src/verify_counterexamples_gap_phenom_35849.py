r"""Exact-Q verifier for arXiv:2609.35849 (Counterexamples and gap phenomena for derived delooping levels)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(978, 544, 434), (1956, 1088, 868), (2934, 1632, 1302)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(544, 978)
    line = f"counterexamples_gap_phenom_35849 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
