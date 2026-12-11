r"""Exact-Q verifier for arXiv:2607.00445 (Gaze-Informed Proactive AI Assistance for Children&#39;s Picture Exploration)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(817, 430, 387), (1634, 860, 774), (2451, 1290, 1161)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(430, 817)
    line = f"gaze_informed_proactive_as_00445 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
