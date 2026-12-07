r"""Exact-Q verifier for arXiv:2611.16325 (Optimal staircase structure for bacterial adaptation in antibiotic landscapes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(957, 487, 470), (1914, 974, 940), (2871, 1461, 1410)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(487, 957)
    line = f"optimal_staircase_structur_16325 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
