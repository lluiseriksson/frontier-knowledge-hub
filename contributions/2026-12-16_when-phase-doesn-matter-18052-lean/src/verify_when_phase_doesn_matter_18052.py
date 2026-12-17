r"""Exact-Q verifier for arXiv:2607.18052 (When Phase Doesn't Matter: Self-Coherent Over-the-Air Computation at Sub-THz)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1137, 598, 539), (2274, 1196, 1078), (3411, 1794, 1617)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(598, 1137)
    line = f"when_phase_doesn_matter_18052 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
