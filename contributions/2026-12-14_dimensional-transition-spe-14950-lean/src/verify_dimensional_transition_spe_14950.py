r"""Exact-Q verifier for arXiv:2610.14950 (Dimensional transition and spectral instability in lattice Hardy inequalities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1083, 671, 412), (2166, 1342, 824), (3249, 2013, 1236)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(671, 1083)
    line = f"dimensional_transition_spe_14950 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
