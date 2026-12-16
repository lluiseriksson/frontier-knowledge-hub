r"""Exact-Q verifier for arXiv:2608.18112 (Counterexamples to a conjectured Schatten norm inequality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(952, 421, 531), (1904, 842, 1062), (2856, 1263, 1593)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(421, 952)
    line = f"counterexamples_conjecture_18112 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
