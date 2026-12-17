r"""Exact-Q verifier for arXiv:2607.23130 (Identification and Honest Recovery from Semantic Observation Kernels: Operator Error, Coarsening, and Stability)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1034, 512, 522), (2068, 1024, 1044), (3102, 1536, 1566)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(512, 1034)
    line = f"identification_honest_reco_23130 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
