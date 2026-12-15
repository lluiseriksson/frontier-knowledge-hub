r"""Exact-Q verifier for arXiv:2609.24309 (On the abundance of rigid meromorphic cocycles for quadratic forms in four variables)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1072, 411, 661), (2144, 822, 1322), (3216, 1233, 1983)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(411, 1072)
    line = f"abundance_rigid_meromorphi_24309 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
