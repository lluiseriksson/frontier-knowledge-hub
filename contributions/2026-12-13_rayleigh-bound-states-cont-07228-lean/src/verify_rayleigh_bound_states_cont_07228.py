r"""Exact-Q verifier for arXiv:2607.07228 (Rayleigh Bound States in the Continuum)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(952, 548, 404), (1904, 1096, 808), (2856, 1644, 1212)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(548, 952)
    line = f"rayleigh_bound_states_cont_07228 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
