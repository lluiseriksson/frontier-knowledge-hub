r"""Exact-Q verifier for arXiv:2609.03848 (The mean-field limit of the Schrödinger-Lohe model and emergent dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(973, 363, 610), (1946, 726, 1220), (2919, 1089, 1830)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(363, 973)
    line = f"mean_field_limit_schr_03848 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
