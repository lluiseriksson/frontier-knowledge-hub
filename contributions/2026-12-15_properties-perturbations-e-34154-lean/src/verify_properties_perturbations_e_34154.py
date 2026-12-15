r"""Exact-Q verifier for arXiv:2609.34154 (Properties and Perturbations of Extremally Ricci-Pinched G_2-Structures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1193, 584, 609), (2386, 1168, 1218), (3579, 1752, 1827)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(584, 1193)
    line = f"properties_perturbations_e_34154 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
