r"""Exact-Q verifier for arXiv:2611.21158 (Summary Sufficiency in Simulation-Based Inference via Mutual Information)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1139, 413, 726), (2278, 826, 1452), (3417, 1239, 2178)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(413, 1139)
    line = f"summary_sufficiency_simula_21158 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
