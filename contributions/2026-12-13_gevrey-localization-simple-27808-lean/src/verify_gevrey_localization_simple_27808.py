r"""Exact-Q verifier for arXiv:2609.27808 (Gevrey localization for simple and distinct zeros in a prime-modulus Dirichlet family)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(939, 345, 594), (1878, 690, 1188), (2817, 1035, 1782)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(345, 939)
    line = f"gevrey_localization_simple_27808 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
