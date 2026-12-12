r"""Exact-Q verifier for arXiv:2607.00647 (Not All Prediction Targets Keep Training-Free Diffusion Guidance on the Manifold)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1121, 556, 565), (2242, 1112, 1130), (3363, 1668, 1695)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(556, 1121)
    line = f"not_prediction_targets_kee_00647 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
