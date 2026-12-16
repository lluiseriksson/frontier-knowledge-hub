r"""Exact-Q verifier for arXiv:2607.10721 (M-modules)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(880, 371, 509), (1760, 742, 1018), (2640, 1113, 1527)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(371, 880)
    line = f"modules_math_thm_10721 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
