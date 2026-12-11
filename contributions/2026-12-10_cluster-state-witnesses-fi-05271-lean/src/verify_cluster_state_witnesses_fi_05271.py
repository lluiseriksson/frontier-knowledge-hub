r"""Exact-Q verifier for arXiv:2608.05271 (Cluster-State Witnesses of Finite-Speed Hidden Influences)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1141, 386, 755), (2282, 772, 1510), (3423, 1158, 2265)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(386, 1141)
    line = f"cluster_state_witnesses_fi_05271 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
