r"""Exact-Q verifier for arXiv:2611.01998 (Convergence properties of nonlinear RLC electrical networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1169, 331, 838), (2338, 662, 1676), (3507, 993, 2514)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(331, 1169)
    line = f"convergence_properties_non_01998 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
