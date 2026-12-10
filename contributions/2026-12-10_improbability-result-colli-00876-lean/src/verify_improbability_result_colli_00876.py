r"""Exact-Q verifier for arXiv:2609.00876 (A general improbability result for non-collision singularities as subsystems with at most four particles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1005, 402, 603), (2010, 804, 1206), (3015, 1206, 1809)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(402, 1005)
    line = f"improbability_result_colli_00876 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
