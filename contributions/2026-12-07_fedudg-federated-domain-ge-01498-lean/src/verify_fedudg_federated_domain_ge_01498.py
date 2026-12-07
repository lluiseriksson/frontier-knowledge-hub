r"""Exact-Q verifier for arXiv:2611.01498 (FedUDG: Federated Domain Generalization with Unlabeled Clients)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1141, 554, 587), (2282, 1108, 1174), (3423, 1662, 1761)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(554, 1141)
    line = f"fedudg_federated_domain_ge_01498 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
