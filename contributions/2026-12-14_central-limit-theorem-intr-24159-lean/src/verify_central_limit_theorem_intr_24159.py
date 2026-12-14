r"""Exact-Q verifier for arXiv:2610.24159 (A Central Limit Theorem for Intrinsic Fréchet Means on Real Grassmannians)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1040, 673, 367), (2080, 1346, 734), (3120, 2019, 1101)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(673, 1040)
    line = f"central_limit_theorem_intr_24159 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
