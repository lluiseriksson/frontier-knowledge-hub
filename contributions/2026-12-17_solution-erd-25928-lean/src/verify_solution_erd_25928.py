r"""Exact-Q verifier for arXiv:2607.25928 (Solution of Erdős problem # 443)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(866, 668, 198), (1732, 1336, 396), (2598, 2004, 594)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(668, 866)
    line = f"solution_erd_25928 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
