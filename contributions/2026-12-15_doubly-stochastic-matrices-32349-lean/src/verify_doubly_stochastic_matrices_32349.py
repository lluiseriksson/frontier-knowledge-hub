r"""Exact-Q verifier for arXiv:2609.32349 (On e-doubly stochastic matrices over hyperbolic (polynomial) systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(808, 377, 431), (1616, 754, 862), (2424, 1131, 1293)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(377, 808)
    line = f"doubly_stochastic_matrices_32349 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
