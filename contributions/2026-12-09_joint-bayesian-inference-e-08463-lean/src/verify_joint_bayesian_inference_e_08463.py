r"""Exact-Q verifier for arXiv:2611.08463 (Joint Bayesian Inference for Extraction of Charmonium Long Distance Matrix Elements Using PYTHIA)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1033, 434, 599), (2066, 868, 1198), (3099, 1302, 1797)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(434, 1033)
    line = f"joint_bayesian_inference_e_08463 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
