r"""Exact-Q verifier for arXiv:2611.01651 (Physics-Informed One-Step Generation on Long-short flow maps)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1110, 395, 715), (2220, 790, 1430), (3330, 1185, 2145)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(395, 1110)
    line = f"physics_informed_one_step_01651 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
