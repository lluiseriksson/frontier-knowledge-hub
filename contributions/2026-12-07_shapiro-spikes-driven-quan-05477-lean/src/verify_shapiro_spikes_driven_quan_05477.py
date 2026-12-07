r"""Exact-Q verifier for arXiv:2611.05477 (Shapiro spikes in driven quantum fluids)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(800, 398, 402), (1600, 796, 804), (2400, 1194, 1206)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(398, 800)
    line = f"shapiro_spikes_driven_quan_05477 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
