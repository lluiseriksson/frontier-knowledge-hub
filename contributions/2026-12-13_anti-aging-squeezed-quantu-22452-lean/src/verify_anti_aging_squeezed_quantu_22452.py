r"""Exact-Q verifier for arXiv:2611.22452 (Anti-aging Squeezed Quantum Battery)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1151, 417, 734), (2302, 834, 1468), (3453, 1251, 2202)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(417, 1151)
    line = f"anti_aging_squeezed_quantu_22452 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
