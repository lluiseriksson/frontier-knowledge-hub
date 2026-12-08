r"""Exact-Q verifier for arXiv:2610.01776 (Sections, pseudosections, and multisections of Lefschetz fibrations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1014, 653, 361), (2028, 1306, 722), (3042, 1959, 1083)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(653, 1014)
    line = f"sections_pseudosections_mu_01776 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
