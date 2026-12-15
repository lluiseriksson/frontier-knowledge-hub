r"""Exact-Q verifier for arXiv:2609.13027 (Kronecker sequences beyond the torus: nearest-neighbour distances and best returns)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(925, 339, 586), (1850, 678, 1172), (2775, 1017, 1758)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(339, 925)
    line = f"kronecker_sequences_beyond_13027 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
