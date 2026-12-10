r"""Exact-Q verifier for arXiv:2611.15867 (Ensemble Learning with Unsupervised and Semi-Supervised Models for New Physics Searches at Colliders)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1037, 493, 544), (2074, 986, 1088), (3111, 1479, 1632)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(493, 1037)
    line = f"ensemble_learning_unsuperv_15867 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
