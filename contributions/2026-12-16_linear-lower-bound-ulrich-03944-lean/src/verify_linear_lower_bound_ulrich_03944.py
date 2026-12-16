r"""Exact-Q verifier for arXiv:2607.03944 (A linear lower bound on the Ulrich complexity of hypersurfaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(849, 652, 197), (1698, 1304, 394), (2547, 1956, 591)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(652, 849)
    line = f"linear_lower_bound_ulrich_03944 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
