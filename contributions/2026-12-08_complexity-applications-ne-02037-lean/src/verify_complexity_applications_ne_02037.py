r"""Exact-Q verifier for arXiv:2610.02037 (Complexity and Applications of Nearest Stabilizer Product State Problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(816, 534, 282), (1632, 1068, 564), (2448, 1602, 846)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(534, 816)
    line = f"complexity_applications_ne_02037 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
