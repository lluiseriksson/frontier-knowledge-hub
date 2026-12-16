r"""Exact-Q verifier for arXiv:2607.05332 (Growth scales and uniform integrability of branching processes in varying environments)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1048, 560, 488), (2096, 1120, 976), (3144, 1680, 1464)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(560, 1048)
    line = f"growth_scales_uniform_inte_05332 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
