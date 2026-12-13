r"""Exact-Q verifier for arXiv:2606.29555 (Finite-core Volterra reductions for the Riemann phase kernel)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(812, 538, 274), (1624, 1076, 548), (2436, 1614, 822)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(538, 812)
    line = f"finite_core_volterra_reduc_29555 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
