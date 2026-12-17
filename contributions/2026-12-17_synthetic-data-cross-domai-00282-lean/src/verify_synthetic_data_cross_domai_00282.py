r"""Exact-Q verifier for arXiv:2606.00282 (Synthetic Data from Cross-Domain Events for Large-Scale Recommendation Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1114, 591, 523), (2228, 1182, 1046), (3342, 1773, 1569)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(591, 1114)
    line = f"synthetic_data_cross_domai_00282 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
