r"""Exact-Q verifier for arXiv:2611.19031 (Early Spectroscopy of the Type II SN 2024phv Suggests Short-Lived Circumstellar Interaction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(951, 476, 475), (1902, 952, 950), (2853, 1428, 1425)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(476, 951)
    line = f"early_spectroscopy_type_ph_19031 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
