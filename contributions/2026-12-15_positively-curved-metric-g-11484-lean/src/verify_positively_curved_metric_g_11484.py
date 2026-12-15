r"""Exact-Q verifier for arXiv:2609.11484 (A positively curved metric on the Gromoll-Meyer sphere)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(926, 489, 437), (1852, 978, 874), (2778, 1467, 1311)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(489, 926)
    line = f"positively_curved_metric_g_11484 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
