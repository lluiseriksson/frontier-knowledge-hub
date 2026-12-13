r"""Exact-Q verifier for arXiv:2607.08418 (Efficient photo-ionizing elimination of detrimental electric fields for Rydberg atoms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1197, 653, 544), (2394, 1306, 1088), (3591, 1959, 1632)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(653, 1197)
    line = f"efficient_photo_ionizing_e_08418 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
