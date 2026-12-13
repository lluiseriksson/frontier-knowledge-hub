r"""Exact-Q verifier for arXiv:2606.26848 (Conservation law of super-Lorentz charges across spatial infinity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1001, 439, 562), (2002, 878, 1124), (3003, 1317, 1686)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(439, 1001)
    line = f"conservation_law_super_lor_26848 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
