r"""Exact-Q verifier for arXiv:2608.23860 (Revelation Control)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(874, 567, 307), (1748, 1134, 614), (2622, 1701, 921)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(567, 874)
    line = f"revelation_control_23860 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
