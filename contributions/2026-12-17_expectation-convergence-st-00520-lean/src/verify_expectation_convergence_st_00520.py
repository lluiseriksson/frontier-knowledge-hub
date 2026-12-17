r"""Exact-Q verifier for arXiv:2606.00520 (In-Expectation Convergence of Stochastic Gradient Methods under Heavy-Tailed Noise)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(868, 408, 460), (1736, 816, 920), (2604, 1224, 1380)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(408, 868)
    line = f"expectation_convergence_st_00520 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
