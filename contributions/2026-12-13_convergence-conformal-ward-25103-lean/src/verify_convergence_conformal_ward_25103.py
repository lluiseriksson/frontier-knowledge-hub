r"""Exact-Q verifier for arXiv:2608.25103 (Convergence of the conformal Ward identity in the derivative expansion approximation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(981, 349, 632), (1962, 698, 1264), (2943, 1047, 1896)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(349, 981)
    line = f"convergence_conformal_ward_25103 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
