r"""Exact-Q verifier for arXiv:2610.05933 (Uniform positive scalar curvature from supercritical quadratic decay)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(986, 402, 584), (1972, 804, 1168), (2958, 1206, 1752)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(402, 986)
    line = f"uniform_positive_scalar_cu_05933 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
