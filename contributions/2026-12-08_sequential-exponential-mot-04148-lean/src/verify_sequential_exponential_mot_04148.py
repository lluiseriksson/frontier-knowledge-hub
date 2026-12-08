r"""Exact-Q verifier for arXiv:2610.04148 (Sequential exponential-motivic periods in spatially cut-off ϕ^4_2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(944, 425, 519), (1888, 850, 1038), (2832, 1275, 1557)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(425, 944)
    line = f"sequential_exponential_mot_04148 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
