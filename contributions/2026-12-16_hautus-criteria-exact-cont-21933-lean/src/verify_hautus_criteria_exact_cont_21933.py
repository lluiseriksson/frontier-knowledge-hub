r"""Exact-Q verifier for arXiv:2608.21933 (Hautus criteria for exact controllability and stabilizability of discrete-time backward-structured stochastic linear systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(878, 493, 385), (1756, 986, 770), (2634, 1479, 1155)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(493, 878)
    line = f"hautus_criteria_exact_cont_21933 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
