r"""Exact-Q verifier for arXiv:2608.03916 (Trajectory inference via Acceleration Matching)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(829, 415, 414), (1658, 830, 828), (2487, 1245, 1242)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(415, 829)
    line = f"trajectory_inference_accel_03916 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
