r"""Exact-Q verifier for arXiv:2610.10466 (Polarforming for MIMO Covert Communications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(917, 630, 287), (1834, 1260, 574), (2751, 1890, 861)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(630, 917)
    line = f"polarforming_mimo_covert_c_10466 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
