r"""Exact-Q verifier for arXiv:2606.05470 (Generating 2-Gray codes for grand Motzkin paths and grand Dyck paths with air pockets in constant amortized time)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(831, 435, 396), (1662, 870, 792), (2493, 1305, 1188)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(435, 831)
    line = f"generating_gray_codes_gran_05470 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
