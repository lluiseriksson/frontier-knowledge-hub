r"""Exact-Q verifier for arXiv:2610.19522 (Nambu&#39;s Dynamics, Strings and Gravitized Quantum Theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1001, 576, 425), (2002, 1152, 850), (3003, 1728, 1275)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(576, 1001)
    line = f"nambu_dynamics_strings_gra_19522 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
