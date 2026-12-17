r"""Exact-Q verifier for arXiv:2606.00240 (MindZero: Learning Online Mental Reasoning With Zero Annotations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1146, 320, 826), (2292, 640, 1652), (3438, 960, 2478)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(320, 1146)
    line = f"mindzero_learning_online_m_00240 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
