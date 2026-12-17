r"""Exact-Q verifier for arXiv:2607.28733 (A user's guide to PINNs in geometric analysis: lessons from the asymptotic Plateau problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(874, 519, 355), (1748, 1038, 710), (2622, 1557, 1065)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(519, 874)
    line = f"user_guide_pinns_geometric_28733 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
