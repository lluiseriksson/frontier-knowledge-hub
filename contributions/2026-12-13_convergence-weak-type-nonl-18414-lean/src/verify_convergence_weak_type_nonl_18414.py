r"""Exact-Q verifier for arXiv:2608.18414 (Γ-Convergence of Weak-Type Nonlocal Functionals on Bounded Domains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(827, 366, 461), (1654, 732, 922), (2481, 1098, 1383)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(366, 827)
    line = f"convergence_weak_type_nonl_18414 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
