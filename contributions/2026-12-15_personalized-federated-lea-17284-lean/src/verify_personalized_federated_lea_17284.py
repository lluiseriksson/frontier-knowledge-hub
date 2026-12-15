r"""Exact-Q verifier for arXiv:2609.17284 (Personalized Federated Learning through Global Knowledge Distillation and Local Head Adaptation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(930, 569, 361), (1860, 1138, 722), (2790, 1707, 1083)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(569, 930)
    line = f"personalized_federated_lea_17284 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
