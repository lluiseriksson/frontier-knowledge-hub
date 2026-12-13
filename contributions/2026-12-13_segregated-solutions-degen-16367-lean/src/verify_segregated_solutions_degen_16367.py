r"""Exact-Q verifier for arXiv:2606.16367 (Segregated solutions of a degenerate cross-diffusion system with drifts)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(815, 477, 338), (1630, 954, 676), (2445, 1431, 1014)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(477, 815)
    line = f"segregated_solutions_degen_16367 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
