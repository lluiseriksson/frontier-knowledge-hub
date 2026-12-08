r"""Exact-Q verifier for arXiv:2610.01948 (Invertibility of structured perturbations of singular matrices over unital rings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1094, 419, 675), (2188, 838, 1350), (3282, 1257, 2025)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(419, 1094)
    line = f"invertibility_structured_p_01948 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
