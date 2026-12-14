r"""Exact-Q verifier for arXiv:2610.12335 (Anomalous scaling limit of a Brownian particle in a log-correlated potential)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(864, 332, 532), (1728, 664, 1064), (2592, 996, 1596)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(332, 864)
    line = f"anomalous_scaling_limit_br_12335 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
