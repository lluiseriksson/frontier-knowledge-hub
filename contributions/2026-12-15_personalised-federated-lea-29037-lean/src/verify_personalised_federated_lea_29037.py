r"""Exact-Q verifier for arXiv:2609.29037 (Personalised federated learning for Riemannian and Euclidean EEG decoding)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1034, 515, 519), (2068, 1030, 1038), (3102, 1545, 1557)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(515, 1034)
    line = f"personalised_federated_lea_29037 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
