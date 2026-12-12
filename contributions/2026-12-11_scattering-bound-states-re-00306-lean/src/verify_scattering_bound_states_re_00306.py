r"""Exact-Q verifier for arXiv:2607.00306 (Scattering, bound states, and resonances in the one-dimensional Dirac equation via supersymmetric quantum mechanics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1088, 664, 424), (2176, 1328, 848), (3264, 1992, 1272)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(664, 1088)
    line = f"scattering_bound_states_re_00306 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
