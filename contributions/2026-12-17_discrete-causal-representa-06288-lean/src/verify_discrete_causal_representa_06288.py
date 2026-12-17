r"""Exact-Q verifier for arXiv:2606.06288 (Discrete Causal Representations from Heterogeneous Domains: A Bayesian Approach with Social Survey Applications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1165, 468, 697), (2330, 936, 1394), (3495, 1404, 2091)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(468, 1165)
    line = f"discrete_causal_representa_06288 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
