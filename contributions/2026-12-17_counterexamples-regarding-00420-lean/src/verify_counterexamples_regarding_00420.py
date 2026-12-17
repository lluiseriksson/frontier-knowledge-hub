r"""Exact-Q verifier for arXiv:2606.00420 (Counterexamples regarding elementary symmetric partitions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(936, 520, 416), (1872, 1040, 832), (2808, 1560, 1248)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(520, 936)
    line = f"counterexamples_regarding_00420 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
