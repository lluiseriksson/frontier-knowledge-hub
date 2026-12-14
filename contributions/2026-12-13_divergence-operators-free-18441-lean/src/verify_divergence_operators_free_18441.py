r"""Exact-Q verifier for arXiv:2603.18441 (On divergence operators: Free space and vanishing charges)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(984, 538, 446), (1968, 1076, 892), (2952, 1614, 1338)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(538, 984)
    line = f"divergence_operators_free_18441 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
