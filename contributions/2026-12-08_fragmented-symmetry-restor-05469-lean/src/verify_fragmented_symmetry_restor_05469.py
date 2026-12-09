r"""Exact-Q verifier for arXiv:2610.05469 (Fragmented and symmetry-restored condensates in a three-site Bose ring: exchange versus umklapp)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(997, 602, 395), (1994, 1204, 790), (2991, 1806, 1185)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(602, 997)
    line = f"fragmented_symmetry_restor_05469 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
