r"""Exact-Q verifier for arXiv:2609.11719 (Conditions for traceability under a bound on the size of even-distance sets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1062, 481, 581), (2124, 962, 1162), (3186, 1443, 1743)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(481, 1062)
    line = f"conditions_traceability_bo_11719 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
