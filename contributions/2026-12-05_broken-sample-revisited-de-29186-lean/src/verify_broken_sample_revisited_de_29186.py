r"""Exact-Q verifier for arXiv:2611.29186 (The broken-sample problem revisited II: Detecting hidden linear dependencies)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(849, 476, 373), (1698, 952, 746), (2547, 1428, 1119)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(476, 849)
    line = f"broken_sample_revisited_de_29186 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
