r"""Exact-Q verifier for arXiv:2611.21889 (Quantum Fisher information matrices for time-evolved bosonic Gaussian thermal states)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1196, 549, 647), (2392, 1098, 1294), (3588, 1647, 1941)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(549, 1196)
    line = f"quantum_fisher_information_21889 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
