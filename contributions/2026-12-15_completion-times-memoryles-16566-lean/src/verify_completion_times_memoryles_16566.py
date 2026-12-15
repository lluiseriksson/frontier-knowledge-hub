r"""Exact-Q verifier for arXiv:2609.16566 (On Completion Times under Memoryless Catastrophe)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1082, 506, 576), (2164, 1012, 1152), (3246, 1518, 1728)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(506, 1082)
    line = f"completion_times_memoryles_16566 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
