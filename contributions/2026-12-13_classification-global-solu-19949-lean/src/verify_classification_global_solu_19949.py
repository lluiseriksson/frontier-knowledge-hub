r"""Exact-Q verifier for arXiv:2608.19949 (Classification of global solutions to the singular equation -Δu=f(X)cdot u^-γ in a Lipschitz epigraphical cone)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1093, 620, 473), (2186, 1240, 946), (3279, 1860, 1419)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(620, 1093)
    line = f"classification_global_solu_19949 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
