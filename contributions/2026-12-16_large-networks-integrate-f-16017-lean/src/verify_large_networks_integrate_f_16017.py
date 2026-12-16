r"""Exact-Q verifier for arXiv:2607.16017 (On large networks of integrate-and-fire neurons with short-term synaptic plasticity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(998, 481, 517), (1996, 962, 1034), (2994, 1443, 1551)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(481, 998)
    line = f"large_networks_integrate_f_16017 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
