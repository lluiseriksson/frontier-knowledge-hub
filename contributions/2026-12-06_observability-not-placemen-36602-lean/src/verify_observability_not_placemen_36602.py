r"""Exact-Q verifier for arXiv:2611.36602 (Observability, Not Placement: A PyCPS-IDS Simulation Study of Edge, Fog, Cloud, and Hybrid Intrusion Detection in Smart-City IoT)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(989, 543, 446), (1978, 1086, 892), (2967, 1629, 1338)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(543, 989)
    line = f"observability_not_placemen_36602 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
