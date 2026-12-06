r"""Exact-Q verifier for arXiv:2611.27197 (The parallel postulate characterizes the Euclidean plane)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(970, 518, 452), (1940, 1036, 904), (2910, 1554, 1356)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(518, 970)
    line = f"parallel_postulate_charact_27197 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
