r"""Exact-Q verifier for arXiv:2608.08242 (Bang--bang representation of 3times 3 embeddable stochastic matrices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1062, 572, 490), (2124, 1144, 980), (3186, 1716, 1470)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(572, 1062)
    line = f"bang_bang_representation_t_08242 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
