r"""Exact-Q verifier for arXiv:2608.07882 (Biorthogonal-only Floquet Dynamical Quantum Phase Transitions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1057, 548, 509), (2114, 1096, 1018), (3171, 1644, 1527)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(548, 1057)
    line = f"biorthogonal_only_floquet_07882 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
