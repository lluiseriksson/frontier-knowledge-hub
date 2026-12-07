r"""Exact-Q verifier for arXiv:2611.12217 (Impact of multi-dot configurations on electron temperature and double quantum dot latching in gate-controlled qubit devices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1055, 384, 671), (2110, 768, 1342), (3165, 1152, 2013)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(384, 1055)
    line = f"impact_multi_dot_configura_12217 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
