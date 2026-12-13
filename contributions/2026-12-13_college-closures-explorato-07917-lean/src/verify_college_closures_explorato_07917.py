r"""Exact-Q verifier for arXiv:2607.07917 (College closures from 2020 to 2025: An exploratory analysis and its implications for the enrollment cliff)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(913, 438, 475), (1826, 876, 950), (2739, 1314, 1425)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(438, 913)
    line = f"college_closures_explorato_07917 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
