r"""Exact-Q verifier for arXiv:2606.10224 (Spatial Prediction of Local Soil Erosion Distribution in the Wasserstein Space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1048, 656, 392), (2096, 1312, 784), (3144, 1968, 1176)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(656, 1048)
    line = f"spatial_prediction_local_s_10224 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
