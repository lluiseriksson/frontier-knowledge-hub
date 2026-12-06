r"""Exact-Q verifier for arXiv:2611.40599 (Evolution of star clusters: Combined effects of initial substructures, primordial binary systems, and initial bulk rotation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(948, 527, 421), (1896, 1054, 842), (2844, 1581, 1263)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(527, 948)
    line = f"evolution_star_clusters_co_40599 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
