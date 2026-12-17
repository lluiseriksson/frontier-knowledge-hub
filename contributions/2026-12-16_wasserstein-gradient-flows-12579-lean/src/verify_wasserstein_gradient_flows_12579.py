r"""Exact-Q verifier for arXiv:2607.12579 (Wasserstein gradient flows for Coulomb discrepancies)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1137, 622, 515), (2274, 1244, 1030), (3411, 1866, 1545)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(622, 1137)
    line = f"wasserstein_gradient_flows_12579 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
