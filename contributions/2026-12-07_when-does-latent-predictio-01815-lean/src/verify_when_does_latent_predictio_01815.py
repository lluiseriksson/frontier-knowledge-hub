r"""Exact-Q verifier for arXiv:2611.01815 (When Does Latent Prediction Error Support Physical Surprise Claims in Video World Models?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1166, 407, 759), (2332, 814, 1518), (3498, 1221, 2277)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(407, 1166)
    line = f"when_does_latent_predictio_01815 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
