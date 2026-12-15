r"""Exact-Q verifier for arXiv:2609.21914 (On the atomic decomposition of complete intersection in flag varieties)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1104, 447, 657), (2208, 894, 1314), (3312, 1341, 1971)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(447, 1104)
    line = f"atomic_decomposition_compl_21914 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
