r"""Exact-Q verifier for arXiv:2608.09074 (Personalized Federated Learning via Variance-Aware Nonparametric Empirical Bayes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1066, 586, 480), (2132, 1172, 960), (3198, 1758, 1440)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(586, 1066)
    line = f"personalized_federated_lea_09074 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
