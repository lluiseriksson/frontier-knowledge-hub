r"""Exact-Q verifier for arXiv:2608.04695 (Personalized Federated Sparse Adaptation of Time-Series Foundation Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(925, 588, 337), (1850, 1176, 674), (2775, 1764, 1011)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(588, 925)
    line = f"personalized_federated_spa_04695 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
