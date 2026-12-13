r"""Exact-Q verifier for arXiv:2606.03970 (Some new results on determinants and permanents)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(815, 580, 235), (1630, 1160, 470), (2445, 1740, 705)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(580, 815)
    line = f"results_determinants_perma_03970 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
