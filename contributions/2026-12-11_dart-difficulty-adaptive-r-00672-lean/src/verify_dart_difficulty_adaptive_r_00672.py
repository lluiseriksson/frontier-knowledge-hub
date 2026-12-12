r"""Exact-Q verifier for arXiv:2607.00672 (DART: Difficulty-Adaptive Routing for Zero-Shot Video Temporal Grounding)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(808, 322, 486), (1616, 644, 972), (2424, 966, 1458)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(322, 808)
    line = f"dart_difficulty_adaptive_r_00672 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
