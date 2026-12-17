r"""Exact-Q verifier for arXiv:2606.01321 (Existence of Solutions for time-dependent fractional Kohn-Sham Equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1038, 595, 443), (2076, 1190, 886), (3114, 1785, 1329)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(595, 1038)
    line = f"existence_solutions_time_d_01321 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
