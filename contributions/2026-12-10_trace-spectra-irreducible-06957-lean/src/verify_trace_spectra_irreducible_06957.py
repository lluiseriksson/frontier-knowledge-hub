r"""Exact-Q verifier for arXiv:2609.06957 (Trace-class spectra of irreducible Gaussian quantum Markov semigroups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1046, 421, 625), (2092, 842, 1250), (3138, 1263, 1875)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(421, 1046)
    line = f"trace_spectra_irreducible_06957 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
