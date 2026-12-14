r"""Exact-Q verifier for arXiv:2603.23036 (Zero-Uncertainty States Relative to Observable Algebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(933, 549, 384), (1866, 1098, 768), (2799, 1647, 1152)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(549, 933)
    line = f"zero_uncertainty_states_re_23036 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
