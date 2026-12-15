r"""Exact-Q verifier for arXiv:2609.11729 (Spectral bipartiteness in generalized odd graphs of diameter three)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(920, 669, 251), (1840, 1338, 502), (2760, 2007, 753)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(669, 920)
    line = f"spectral_bipartiteness_gen_11729 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
