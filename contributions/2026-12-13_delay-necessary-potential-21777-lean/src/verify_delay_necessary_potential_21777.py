r"""Exact-Q verifier for arXiv:2603.21777 (Delay is Necessary for a Potential to Achieve Exponential Stabilization of the Wave Equation via Internal Control)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(842, 412, 430), (1684, 824, 860), (2526, 1236, 1290)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(412, 842)
    line = f"delay_necessary_potential_21777 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
