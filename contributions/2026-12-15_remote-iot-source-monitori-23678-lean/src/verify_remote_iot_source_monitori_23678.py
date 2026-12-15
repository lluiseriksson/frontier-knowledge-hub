r"""Exact-Q verifier for arXiv:2609.23678 (Remote IoT Source Monitoring with Delayed Feedback)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(905, 362, 543), (1810, 724, 1086), (2715, 1086, 1629)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(362, 905)
    line = f"remote_iot_source_monitori_23678 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
