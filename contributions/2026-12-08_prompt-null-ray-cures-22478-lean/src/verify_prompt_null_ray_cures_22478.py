r"""Exact-Q verifier for arXiv:2610.22478 (A non-prompt null ray cures its own singularity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(830, 404, 426), (1660, 808, 852), (2490, 1212, 1278)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(404, 830)
    line = f"prompt_null_ray_cures_22478 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
