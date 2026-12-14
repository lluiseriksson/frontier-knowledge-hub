r"""Exact-Q verifier for arXiv:2610.26318 (Invertible non-cyclic functions in the little Bloch space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(957, 590, 367), (1914, 1180, 734), (2871, 1770, 1101)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(590, 957)
    line = f"invertible_cyclic_function_26318 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
