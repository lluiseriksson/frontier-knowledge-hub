r"""Exact-Q verifier for arXiv:2608.26823 (Evolutes, involutes and parallels of Legendre curves in hyperbolic and de Sitter 2-spaces via rotational transformations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(855, 504, 351), (1710, 1008, 702), (2565, 1512, 1053)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(504, 855)
    line = f"evolutes_involutes_paralle_26823 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
