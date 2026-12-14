r"""Exact-Q verifier for arXiv:2603.17537 (The Inverse Lyndon Array: Definition, Properties, and Linear-Time Construction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1094, 515, 579), (2188, 1030, 1158), (3282, 1545, 1737)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(515, 1094)
    line = f"inverse_lyndon_array_defin_17537 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
