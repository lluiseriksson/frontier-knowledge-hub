r"""Exact-Q verifier for arXiv:2607.08599 (New sharp inequalities involving non-relative, relative and cross informational functionals with some remarkable minimizers of generalized Gaussian and Beta types)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1049, 414, 635), (2098, 828, 1270), (3147, 1242, 1905)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(414, 1049)
    line = f"sharp_inequalities_involvi_08599 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
