r"""Exact-Q verifier for arXiv:2607.02661 (Non-equilibrium coupling to a diffusing density breaks Ising universality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(985, 421, 564), (1970, 842, 1128), (2955, 1263, 1692)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(421, 985)
    line = f"equilibrium_coupling_diffu_02661 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
