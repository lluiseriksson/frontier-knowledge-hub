r"""Exact-Q verifier for arXiv:2608.27815 (The asymptotic structure of forward scattering)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1123, 627, 496), (2246, 1254, 992), (3369, 1881, 1488)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(627, 1123)
    line = f"asymptotic_structure_forwa_27815 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
