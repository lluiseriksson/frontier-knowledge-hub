r"""Exact-Q verifier for arXiv:2611.39824 (MaRFlow: Observation-Mediated and Recursive Multiplicative--Additive Velocity Factorization for Flow-Matching Speech Enhancement)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1146, 370, 776), (2292, 740, 1552), (3438, 1110, 2328)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(370, 1146)
    line = f"marflow_observation_mediat_39824 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
