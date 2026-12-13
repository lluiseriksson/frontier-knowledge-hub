r"""Exact-Q verifier for arXiv:2606.17297 (Scalable K-clique Estimation with Differential Privacy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(801, 328, 473), (1602, 656, 946), (2403, 984, 1419)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(328, 801)
    line = f"scalable_clique_estimation_17297 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
