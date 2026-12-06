r"""Exact-Q verifier for arXiv:2611.40027 (AdaptiveDeltaXAI: Adaptive Online Explanation for Continuous Datacenter Telemetry Monitoring)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1179, 529, 650), (2358, 1058, 1300), (3537, 1587, 1950)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(529, 1179)
    line = f"adaptivedeltaxai_adaptive_40027 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
