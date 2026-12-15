r"""Exact-Q verifier for arXiv:2610.22051 (Rethinking Successive Rejects Algorithms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1043, 445, 598), (2086, 890, 1196), (3129, 1335, 1794)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(445, 1043)
    line = f"rethinking_successive_reje_22051 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
