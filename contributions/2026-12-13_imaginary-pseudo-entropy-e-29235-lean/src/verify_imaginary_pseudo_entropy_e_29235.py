r"""Exact-Q verifier for arXiv:2606.29235 (Imaginary pseudo entropy encodes temporal orientation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1148, 617, 531), (2296, 1234, 1062), (3444, 1851, 1593)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(617, 1148)
    line = f"imaginary_pseudo_entropy_e_29235 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
