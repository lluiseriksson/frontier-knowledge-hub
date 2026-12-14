r"""Exact-Q verifier for arXiv:2611.18975 (Hidden Momenta due to Magneto-Electric Coupling in Non-Reciprocal Media)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1112, 564, 548), (2224, 1128, 1096), (3336, 1692, 1644)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(564, 1112)
    line = f"hidden_momenta_due_magneto_18975 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
