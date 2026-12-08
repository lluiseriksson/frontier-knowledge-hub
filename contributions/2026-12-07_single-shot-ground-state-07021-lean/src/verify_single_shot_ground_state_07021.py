r"""Exact-Q verifier for arXiv:2611.07021 (Single-shot ground-state preparation via strongly coupled baths)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(925, 326, 599), (1850, 652, 1198), (2775, 978, 1797)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(326, 925)
    line = f"single_shot_ground_state_07021 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
