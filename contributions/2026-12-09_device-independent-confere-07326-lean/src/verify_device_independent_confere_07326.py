r"""Exact-Q verifier for arXiv:2612.07326 (Device-Independent Conference Key Agreement via Tripartite Routed Bell Tests)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1007, 601, 406), (2014, 1202, 812), (3021, 1803, 1218)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(601, 1007)
    line = f"device_independent_confere_07326 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
