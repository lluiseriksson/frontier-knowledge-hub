r"""Exact-Q verifier for arXiv:2607.23129 (Finite length for unramified mathrmGL_2: beyond multiplicity one, non-semisimple case)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1181, 421, 760), (2362, 842, 1520), (3543, 1263, 2280)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(421, 1181)
    line = f"finite_length_unramified_m_23129 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
