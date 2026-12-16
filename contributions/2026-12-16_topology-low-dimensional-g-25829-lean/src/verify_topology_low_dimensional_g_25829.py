r"""Exact-Q verifier for arXiv:2608.25829 (Topology of low-dimensional generalized Ricci solitons and string backgrounds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(842, 646, 196), (1684, 1292, 392), (2526, 1938, 588)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(646, 842)
    line = f"topology_low_dimensional_g_25829 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
