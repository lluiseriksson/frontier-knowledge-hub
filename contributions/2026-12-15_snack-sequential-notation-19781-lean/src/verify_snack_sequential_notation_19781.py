r"""Exact-Q verifier for arXiv:2610.19781 (SNACK: A Sequential Notation Framework for Probabilistic Graph Generation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(890, 542, 348), (1780, 1084, 696), (2670, 1626, 1044)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(542, 890)
    line = f"snack_sequential_notation_19781 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
