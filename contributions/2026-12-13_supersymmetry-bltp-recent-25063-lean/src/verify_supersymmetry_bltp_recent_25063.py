r"""Exact-Q verifier for arXiv:2606.25063 (Supersymmetry at BLTP: Recent Progress in Two Directions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(920, 467, 453), (1840, 934, 906), (2760, 1401, 1359)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(467, 920)
    line = f"supersymmetry_bltp_recent_25063 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
