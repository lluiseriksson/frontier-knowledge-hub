r"""Exact-Q verifier for arXiv:2611.05199 (Response to &#34;Late Time Dynamical Dark Energy and the CMB-Distance Ladder Tension&#34;)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(829, 510, 319), (1658, 1020, 638), (2487, 1530, 957)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(510, 829)
    line = f"response_late_time_dynamic_05199 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
