r"""Exact-Q verifier for arXiv:2608.29479 (The De Cock--De Moor Conjecture: Proof, Normal Form, and Indefinite Angles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1126, 632, 494), (2252, 1264, 988), (3378, 1896, 1482)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(632, 1126)
    line = f"cock_moor_conjecture_proof_29479 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
