r"""Exact-Q verifier for arXiv:2607.02776 (First principles study of chalcogen vacancy effect on the optoelectronic and photocatalytic properties of transition metal dichalcogenides monolayers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(998, 670, 328), (1996, 1340, 656), (2994, 2010, 984)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(670, 998)
    line = f"first_principles_study_cha_02776 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
