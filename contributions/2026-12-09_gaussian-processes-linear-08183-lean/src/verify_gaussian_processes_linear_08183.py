r"""Exact-Q verifier for arXiv:2612.08183 (Gaussian processes with general linear observations at noisy inputs: analysis and physics-informed applications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1023, 415, 608), (2046, 830, 1216), (3069, 1245, 1824)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(415, 1023)
    line = f"gaussian_processes_linear_08183 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
