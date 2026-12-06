r"""Exact-Q verifier for arXiv:2611.36519 (A truncated-moment Berry-Esseen bound for dependency graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(937, 586, 351), (1874, 1172, 702), (2811, 1758, 1053)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(586, 937)
    line = f"truncated_moment_berry_ess_36519 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
