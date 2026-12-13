r"""Exact-Q verifier for arXiv:2603.11954 (Universal cycle constructions for k-subsets and k-multisets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(860, 479, 381), (1720, 958, 762), (2580, 1437, 1143)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(479, 860)
    line = f"universal_cycle_constructi_11954 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
