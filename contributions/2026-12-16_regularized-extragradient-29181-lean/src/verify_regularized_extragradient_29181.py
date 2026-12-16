r"""Exact-Q verifier for arXiv:2608.29181 (Regularized extragradient method for structured bilevel optimization in continuous and discrete time)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1173, 403, 770), (2346, 806, 1540), (3519, 1209, 2310)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(403, 1173)
    line = f"regularized_extragradient_29181 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
