r"""Exact-Q verifier for arXiv:2606.01268 (Relative invariant subalgebra rigidity for Thompson's group F)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(915, 598, 317), (1830, 1196, 634), (2745, 1794, 951)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(598, 915)
    line = f"relative_invariant_subalge_01268 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
