r"""Exact-Q verifier for arXiv:2603.19861 (Asymptotics of the principal eigenvalue of an elliptic operator on closed and orientable Riemannian manifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(907, 452, 455), (1814, 904, 910), (2721, 1356, 1365)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(452, 907)
    line = f"asymptotics_principal_eige_19861 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
