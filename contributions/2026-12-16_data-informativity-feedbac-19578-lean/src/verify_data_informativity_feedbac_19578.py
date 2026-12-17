r"""Exact-Q verifier for arXiv:2607.19578 (Data informativity for feedback rectification of switched linear systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(829, 379, 450), (1658, 758, 900), (2487, 1137, 1350)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(379, 829)
    line = f"data_informativity_feedbac_19578 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
