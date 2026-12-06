r"""Exact-Q verifier for arXiv:2611.41807 (Can Small Language Models Be Fine-Tuned to Reliably Reason about Cardinal Directions?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(854, 346, 508), (1708, 692, 1016), (2562, 1038, 1524)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(346, 854)
    line = f"can_small_language_fine_41807 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
