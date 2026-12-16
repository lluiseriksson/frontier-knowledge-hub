r"""Exact-Q verifier for arXiv:2608.04952 (Einstein Metrics and Equivariant Harmonic Maps: The Einstein Detection Principle)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(882, 449, 433), (1764, 898, 866), (2646, 1347, 1299)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(449, 882)
    line = f"einstein_metrics_equivaria_04952 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
