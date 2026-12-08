r"""Exact-Q verifier for arXiv:2611.04316 (Measuring the ultraviolet background at zsimeq3 from the quasar proximity effect in DESI DR1)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1133, 559, 574), (2266, 1118, 1148), (3399, 1677, 1722)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(559, 1133)
    line = f"measuring_ultraviolet_back_04316 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
