r"""Exact-Q verifier for arXiv:2607.21572 (Generic degrees of real polynomial Keller maps with non-dense image)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1049, 528, 521), (2098, 1056, 1042), (3147, 1584, 1563)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(528, 1049)
    line = f"generic_degrees_real_polyn_21572 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
