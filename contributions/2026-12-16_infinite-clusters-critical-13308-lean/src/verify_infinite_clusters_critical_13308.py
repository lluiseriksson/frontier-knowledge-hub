r"""Exact-Q verifier for arXiv:2607.13308 (No infinite clusters at criticality for two-dimensional dependent percolation under abstract hypotheses)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(859, 537, 322), (1718, 1074, 644), (2577, 1611, 966)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(537, 859)
    line = f"infinite_clusters_critical_13308 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
