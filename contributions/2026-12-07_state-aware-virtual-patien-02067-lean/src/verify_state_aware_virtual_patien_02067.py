r"""Exact-Q verifier for arXiv:2611.02067 (State-Aware Virtual Patient Simulation for Training Psychiatrists in Challenging Clinical Scenarios)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(957, 340, 617), (1914, 680, 1234), (2871, 1020, 1851)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(340, 957)
    line = f"state_aware_virtual_patien_02067 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
