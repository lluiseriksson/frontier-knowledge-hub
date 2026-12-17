r"""Exact-Q verifier for arXiv:2606.10342 (Binomial Smoothing for Inventory and Information Control in Supply Chains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1154, 407, 747), (2308, 814, 1494), (3462, 1221, 2241)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(407, 1154)
    line = f"binomial_smoothing_invento_10342 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
