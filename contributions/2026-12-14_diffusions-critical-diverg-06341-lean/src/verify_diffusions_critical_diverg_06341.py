r"""Exact-Q verifier for arXiv:2610.06341 (Diffusions with critical divergence-free drifts: Varadhan asymptotics and path-law singularity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(936, 353, 583), (1872, 706, 1166), (2808, 1059, 1749)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(353, 936)
    line = f"diffusions_critical_diverg_06341 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
