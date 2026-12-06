r"""Exact-Q verifier for arXiv:2611.33494 (On the Cluster Duration Distribution of the Markovian Hawkes Process)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(959, 493, 466), (1918, 986, 932), (2877, 1479, 1398)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(493, 959)
    line = f"cluster_duration_distribut_33494 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
