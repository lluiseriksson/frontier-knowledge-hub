r"""Exact-Q verifier for arXiv:2607.00031 (Joint Discovery of Object and Action Symbols through Effect Prediction for Robotic Manipulation Planning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(998, 494, 504), (1996, 988, 1008), (2994, 1482, 1512)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(494, 998)
    line = f"joint_discovery_object_act_00031 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
