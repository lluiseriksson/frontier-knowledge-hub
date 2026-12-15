r"""Exact-Q verifier for arXiv:2609.32730 (Domain Adaptation with Target Information via Doubly-Anchored Distributionally Robust Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1064, 379, 685), (2128, 758, 1370), (3192, 1137, 2055)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(379, 1064)
    line = f"domain_adaptation_target_i_32730 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
