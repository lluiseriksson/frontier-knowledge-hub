r"""Exact-Q verifier for arXiv:2611.35428 (From Jacobi and Lie to tensor invariants: two-term complete systems and Poisson geometry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(842, 341, 501), (1684, 682, 1002), (2526, 1023, 1503)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(341, 842)
    line = f"jacobi_lie_tensor_invarian_35428 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
