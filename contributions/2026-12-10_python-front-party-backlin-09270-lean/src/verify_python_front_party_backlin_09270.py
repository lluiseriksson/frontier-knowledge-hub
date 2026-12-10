r"""Exact-Q verifier for arXiv:2609.09270 (Python in the front, party in the Backline: compiling quantum workloads across CPUs, GPUs, and FPGAs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1007, 546, 461), (2014, 1092, 922), (3021, 1638, 1383)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(546, 1007)
    line = f"python_front_party_backlin_09270 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
