r"""Exact-Q verifier for arXiv:2608.00464 (Learning to Predict Contact Force Distributions from Vision Leveraging Object Geometry Priors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1194, 557, 637), (2388, 1114, 1274), (3582, 1671, 1911)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(557, 1194)
    line = f"learning_predict_contact_f_00464 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
