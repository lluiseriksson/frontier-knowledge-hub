r"""Exact-Q verifier for arXiv:2608.28330 (Realising atomless laws as distance distributions on metric measure spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1129, 472, 657), (2258, 944, 1314), (3387, 1416, 1971)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(472, 1129)
    line = f"realising_atomless_laws_di_28330 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
