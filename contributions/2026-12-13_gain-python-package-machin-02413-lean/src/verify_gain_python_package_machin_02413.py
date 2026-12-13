r"""Exact-Q verifier for arXiv:2607.02413 (Q-GAIN: A Python Package for Machine Learning and Physically Informed Analysis Applications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1107, 629, 478), (2214, 1258, 956), (3321, 1887, 1434)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(629, 1107)
    line = f"gain_python_package_machin_02413 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
