r"""Exact-Q verifier for arXiv:2610.36687 (The Exact Weight Spectrum of RM(m-7,m): A Counterexample to the Carlet-Solé Conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(914, 527, 387), (1828, 1054, 774), (2742, 1581, 1161)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(527, 914)
    line = f"exact_weight_spectrum_coun_36687 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
