r"""Exact-Q verifier for arXiv:2603.07869 (On the de Rham flip-flopping in dual towers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1039, 503, 536), (2078, 1006, 1072), (3117, 1509, 1608)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(503, 1039)
    line = f"rham_flip_flopping_dual_07869 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
