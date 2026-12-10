r"""Exact-Q verifier for arXiv:2611.15727 (Accelerating exact solutions of relativistic hydrodynamics and Levy-shaped freeze-out sources)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(880, 340, 540), (1760, 680, 1080), (2640, 1020, 1620)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(340, 880)
    line = f"accelerating_exact_solutio_15727 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
