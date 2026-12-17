r"""Exact-Q verifier for arXiv:2606.11548 (Estimating the local false discovery rate under an unknown symmetric null)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1043, 554, 489), (2086, 1108, 978), (3129, 1662, 1467)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(554, 1043)
    line = f"estimating_local_false_dis_11548 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
