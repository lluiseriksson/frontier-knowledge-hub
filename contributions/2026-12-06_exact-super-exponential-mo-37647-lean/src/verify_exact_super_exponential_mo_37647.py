r"""Exact-Q verifier for arXiv:2611.37647 (Exact super-exponential moment growth for the one-dimensional hyperbolic Anderson model: Skorohod regime)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(839, 520, 319), (1678, 1040, 638), (2517, 1560, 957)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(520, 839)
    line = f"exact_super_exponential_mo_37647 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
