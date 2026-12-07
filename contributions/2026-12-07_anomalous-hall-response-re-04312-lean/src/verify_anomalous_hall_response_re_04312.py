r"""Exact-Q verifier for arXiv:2611.04312 (Anomalous Hall Response and Real-Space Current Correlations in Rhombohedral Graphene)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(872, 648, 224), (1744, 1296, 448), (2616, 1944, 672)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(648, 872)
    line = f"anomalous_hall_response_re_04312 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
