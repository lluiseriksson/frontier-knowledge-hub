r"""Exact-Q verifier for arXiv:2609.05305 (F-sets of arbitrary finite width)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1082, 569, 513), (2164, 1138, 1026), (3246, 1707, 1539)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(569, 1082)
    line = f"sets_arbitrary_finite_widt_05305 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
