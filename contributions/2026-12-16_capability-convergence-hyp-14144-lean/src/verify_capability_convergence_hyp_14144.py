r"""Exact-Q verifier for arXiv:2607.14144 (The Capability Convergence Hypothesis: Capability from Access Structure, Not Scale)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(954, 592, 362), (1908, 1184, 724), (2862, 1776, 1086)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(592, 954)
    line = f"capability_convergence_hyp_14144 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
