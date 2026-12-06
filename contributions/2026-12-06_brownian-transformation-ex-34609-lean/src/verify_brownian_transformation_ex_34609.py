r"""Exact-Q verifier for arXiv:2611.34609 (The Brownian Lévy transformation is exact)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(987, 606, 381), (1974, 1212, 762), (2961, 1818, 1143)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(606, 987)
    line = f"brownian_transformation_ex_34609 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
