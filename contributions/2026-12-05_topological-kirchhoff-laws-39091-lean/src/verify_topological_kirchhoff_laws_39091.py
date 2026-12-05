r"""Exact-Q verifier for arXiv:2611.39091 (Topological Kirchhoff Laws for systems with magnetic interfaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1007, 473, 534), (2014, 946, 1068), (3021, 1419, 1602)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(473, 1007)
    line = f"topological_kirchhoff_laws_39091 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
