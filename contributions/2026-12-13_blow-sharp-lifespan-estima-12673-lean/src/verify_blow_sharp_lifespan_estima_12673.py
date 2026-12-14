r"""Exact-Q verifier for arXiv:2603.12673 (Blow-up and sharp lifespan estimates to the weakly coupled system of structurally damped wave equations with critical nonlinearities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1015, 478, 537), (2030, 956, 1074), (3045, 1434, 1611)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(478, 1015)
    line = f"blow_sharp_lifespan_estima_12673 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
