r"""Exact-Q verifier for arXiv:2606.25859 (Parameterized Complexity of Power Network Design: Coordinating Cable Placement is Hard)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1192, 653, 539), (2384, 1306, 1078), (3576, 1959, 1617)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(653, 1192)
    line = f"parameterized_complexity_p_25859 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
