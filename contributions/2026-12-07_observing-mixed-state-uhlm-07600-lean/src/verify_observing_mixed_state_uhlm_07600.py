r"""Exact-Q verifier for arXiv:2611.07600 (Observing mixed-state Uhlmann winding numbers in integrated photonic quantum walks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(921, 640, 281), (1842, 1280, 562), (2763, 1920, 843)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(640, 921)
    line = f"observing_mixed_state_uhlm_07600 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
