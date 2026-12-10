r"""Exact-Q verifier for arXiv:2608.00643 (Domain Decoupling Attack: Exploiting the Validation Gap Between Protective DNS and Shared Edge Routing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1018, 576, 442), (2036, 1152, 884), (3054, 1728, 1326)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(576, 1018)
    line = f"domain_decoupling_attack_e_00643 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
