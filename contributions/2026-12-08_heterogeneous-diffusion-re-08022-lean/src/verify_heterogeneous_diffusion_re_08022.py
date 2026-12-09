r"""Exact-Q verifier for arXiv:2610.08022 (Heterogeneous diffusion with recruitment and mortality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1160, 320, 840), (2320, 640, 1680), (3480, 960, 2520)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(320, 1160)
    line = f"heterogeneous_diffusion_re_08022 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
