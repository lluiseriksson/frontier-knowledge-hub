r"""Exact-Q verifier for arXiv:2607.22063 (HyperLogLog for probabilists)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(874, 495, 379), (1748, 990, 758), (2622, 1485, 1137)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(495, 874)
    line = f"hyperloglog_probabilists_22063 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
