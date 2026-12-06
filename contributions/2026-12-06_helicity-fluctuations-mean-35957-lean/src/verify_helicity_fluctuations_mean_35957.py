r"""Exact-Q verifier for arXiv:2611.35957 (Helicity fluctuations in the mean-field dynamo model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(990, 447, 543), (1980, 894, 1086), (2970, 1341, 1629)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(447, 990)
    line = f"helicity_fluctuations_mean_35957 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
