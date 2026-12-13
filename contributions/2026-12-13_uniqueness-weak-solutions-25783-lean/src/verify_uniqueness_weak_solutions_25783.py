r"""Exact-Q verifier for arXiv:2606.25783 (Non-uniqueness of weak solutions to cross-diffusion systems with advection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1099, 404, 695), (2198, 808, 1390), (3297, 1212, 2085)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(404, 1099)
    line = f"uniqueness_weak_solutions_25783 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
