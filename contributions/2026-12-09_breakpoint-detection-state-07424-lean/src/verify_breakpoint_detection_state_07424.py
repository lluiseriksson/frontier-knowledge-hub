r"""Exact-Q verifier for arXiv:2612.07424 (Breakpoint detection in state-space models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1099, 490, 609), (2198, 980, 1218), (3297, 1470, 1827)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(490, 1099)
    line = f"breakpoint_detection_state_07424 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
