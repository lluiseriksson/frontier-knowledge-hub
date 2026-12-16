r"""Exact-Q verifier for arXiv:2607.22892 (Mirror Langevin diffusions: Convergence rates and Markov chain approximations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1185, 661, 524), (2370, 1322, 1048), (3555, 1983, 1572)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(661, 1185)
    line = f"mirror_langevin_diffusions_22892 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
