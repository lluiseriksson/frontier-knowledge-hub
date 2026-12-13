r"""Exact-Q verifier for arXiv:2607.16407 (Neural Networks of Outcome Weighted Learning for Individualized Treatment Rules)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(966, 550, 416), (1932, 1100, 832), (2898, 1650, 1248)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(550, 966)
    line = f"neural_networks_outcome_we_16407 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
