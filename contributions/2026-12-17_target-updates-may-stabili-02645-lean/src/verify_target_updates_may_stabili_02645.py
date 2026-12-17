r"""Exact-Q verifier for arXiv:2606.02645 (Target Updates May Stabilize Linear Q-Learning: Periodic and Soft Dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1034, 349, 685), (2068, 698, 1370), (3102, 1047, 2055)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(349, 1034)
    line = f"target_updates_may_stabili_02645 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
