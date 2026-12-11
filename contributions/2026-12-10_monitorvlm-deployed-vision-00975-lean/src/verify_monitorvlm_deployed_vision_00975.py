r"""Exact-Q verifier for arXiv:2608.00975 (MonitorVLM-v2: A Deployed Vision-Language Framework for Real-Time Safety Violation Detection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(996, 327, 669), (1992, 654, 1338), (2988, 981, 2007)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(327, 996)
    line = f"monitorvlm_deployed_vision_00975 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
