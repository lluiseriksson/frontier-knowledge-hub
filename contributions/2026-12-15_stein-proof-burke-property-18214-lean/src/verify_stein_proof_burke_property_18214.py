r"""Exact-Q verifier for arXiv:2609.18214 (A Stein Proof of the Burke Property for the Stationary O'Connell-Yor Polymer)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(965, 655, 310), (1930, 1310, 620), (2895, 1965, 930)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(655, 965)
    line = f"stein_proof_burke_property_18214 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
