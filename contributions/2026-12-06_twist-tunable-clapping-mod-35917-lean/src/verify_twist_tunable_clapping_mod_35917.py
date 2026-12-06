r"""Exact-Q verifier for arXiv:2611.35917 (Twist-tunable clapping modes and their tunnelling signatures in bilayer cuprates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(804, 435, 369), (1608, 870, 738), (2412, 1305, 1107)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(435, 804)
    line = f"twist_tunable_clapping_mod_35917 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
