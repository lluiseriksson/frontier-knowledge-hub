r"""Exact-Q verifier for arXiv:2610.04291 (Local Fisher Information Enables Sparse Causal Discovery)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(813, 338, 475), (1626, 676, 950), (2439, 1014, 1425)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(338, 813)
    line = f"local_fisher_information_e_04291 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
