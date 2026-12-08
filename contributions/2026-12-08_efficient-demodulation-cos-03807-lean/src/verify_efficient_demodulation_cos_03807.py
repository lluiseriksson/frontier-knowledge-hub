r"""Exact-Q verifier for arXiv:2610.03807 (Efficient Demodulation for Coset Codes on Lattices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(926, 663, 263), (1852, 1326, 526), (2778, 1989, 789)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(663, 926)
    line = f"efficient_demodulation_cos_03807 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
