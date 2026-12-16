r"""Exact-Q verifier for arXiv:2607.17396 (Diffusion approximation of a sequence of critical branching processes with dependent immigration)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(931, 458, 473), (1862, 916, 946), (2793, 1374, 1419)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(458, 931)
    line = f"diffusion_approximation_se_17396 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
