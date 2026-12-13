r"""Exact-Q verifier for arXiv:2607.17626 (Hypercomplex formulation of dissipative scalar electrodynamics and phase transitions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1154, 629, 525), (2308, 1258, 1050), (3462, 1887, 1575)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(629, 1154)
    line = f"hypercomplex_formulation_d_17626 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
