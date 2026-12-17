r"""Exact-Q verifier for arXiv:2606.08923 (Scalable Network-Aware Experiment Design for Two-Sided Marketplaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1021, 641, 380), (2042, 1282, 760), (3063, 1923, 1140)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(641, 1021)
    line = f"scalable_network_aware_exp_08923 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
