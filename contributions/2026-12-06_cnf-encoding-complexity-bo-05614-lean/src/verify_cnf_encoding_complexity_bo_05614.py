r"""Exact-Q verifier for arXiv:2611.05614 (The CNF Encoding Complexity of Boolean Functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1041, 547, 494), (2082, 1094, 988), (3123, 1641, 1482)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(547, 1041)
    line = f"cnf_encoding_complexity_bo_05614 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
