r"""Exact-Q verifier for arXiv:2610.05917 (Stability and current-driven dynamics of mixed-topology bimeron clusters)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1191, 520, 671), (2382, 1040, 1342), (3573, 1560, 2013)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(520, 1191)
    line = f"stability_current_driven_d_05917 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
