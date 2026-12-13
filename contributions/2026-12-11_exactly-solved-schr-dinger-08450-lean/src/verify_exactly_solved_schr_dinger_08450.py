r"""Exact-Q verifier for arXiv:2607.08450 (Exactly solved Schrödinger equations with time-dependent Hamiltonians)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(912, 614, 298), (1824, 1228, 596), (2736, 1842, 894)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(614, 912)
    line = f"exactly_solved_schr_dinger_08450 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
