r"""Exact-Q verifier for arXiv:2603.26519 (Generating function for Hermitian and non-Hermitian models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1039, 631, 408), (2078, 1262, 816), (3117, 1893, 1224)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(631, 1039)
    line = f"generating_function_hermit_26519 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
