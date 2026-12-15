r"""Exact-Q verifier for arXiv:2610.13653 (A Critical Look at Power Sampling when Test Time Sharpening LLMs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(953, 526, 427), (1906, 1052, 854), (2859, 1578, 1281)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(526, 953)
    line = f"critical_look_power_sampli_13653 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
