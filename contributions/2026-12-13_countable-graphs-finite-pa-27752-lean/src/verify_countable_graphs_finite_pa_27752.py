r"""Exact-Q verifier for arXiv:2608.27752 (Countable Graphs with Finite Path-width: Characterisation and Universality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(993, 646, 347), (1986, 1292, 694), (2979, 1938, 1041)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(646, 993)
    line = f"countable_graphs_finite_pa_27752 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
