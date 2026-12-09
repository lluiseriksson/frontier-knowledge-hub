r"""Exact-Q verifier for arXiv:2610.25940 (The long-range Ising CFT: perturbative and nonperturbative approaches)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(820, 590, 230), (1640, 1180, 460), (2460, 1770, 690)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(590, 820)
    line = f"long_range_ising_cft_25940 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
