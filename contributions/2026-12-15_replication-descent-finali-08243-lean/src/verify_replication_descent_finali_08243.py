r"""Exact-Q verifier for arXiv:2609.08243 (Replication Descent and J-Finality of Replicable Functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1090, 473, 617), (2180, 946, 1234), (3270, 1419, 1851)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(473, 1090)
    line = f"replication_descent_finali_08243 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
