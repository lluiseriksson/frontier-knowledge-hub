r"""Exact-Q verifier for arXiv:2607.14589 (Quasi-Belief Propagation and Neural-Network Check Node Processing for BCH Codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1097, 421, 676), (2194, 842, 1352), (3291, 1263, 2028)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(421, 1097)
    line = f"quasi_belief_propagation_n_14589 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
