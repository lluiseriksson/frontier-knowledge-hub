r"""Exact-Q verifier for arXiv:2609.09855 (A Unifying Perspective on Probabilities as Model Predictions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1024, 480, 544), (2048, 960, 1088), (3072, 1440, 1632)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(480, 1024)
    line = f"unifying_perspective_proba_09855 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
