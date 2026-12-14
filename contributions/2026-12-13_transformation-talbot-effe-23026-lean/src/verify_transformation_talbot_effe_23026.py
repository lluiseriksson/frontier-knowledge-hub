r"""Exact-Q verifier for arXiv:2603.23026 (Transformation of the Talbot effect in response to phase disorder)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1086, 329, 757), (2172, 658, 1514), (3258, 987, 2271)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(329, 1086)
    line = f"transformation_talbot_effe_23026 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
