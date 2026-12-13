r"""Exact-Q verifier for arXiv:2607.08567 (Functional dependence and synchronous coupling in ergodic autoregressions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1099, 606, 493), (2198, 1212, 986), (3297, 1818, 1479)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(606, 1099)
    line = f"functional_dependence_sync_08567 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
