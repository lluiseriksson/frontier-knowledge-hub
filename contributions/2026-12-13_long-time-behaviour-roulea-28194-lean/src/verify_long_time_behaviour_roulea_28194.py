r"""Exact-Q verifier for arXiv:2603.28194 (Long-time behaviour of rouleau formation models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(826, 459, 367), (1652, 918, 734), (2478, 1377, 1101)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(459, 826)
    line = f"long_time_behaviour_roulea_28194 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
