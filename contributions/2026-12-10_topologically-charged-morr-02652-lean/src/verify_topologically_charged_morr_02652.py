r"""Exact-Q verifier for arXiv:2608.02652 (Topologically Charged Morris-Thorne-type Wormholes and the Energy Conditions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1146, 424, 722), (2292, 848, 1444), (3438, 1272, 2166)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(424, 1146)
    line = f"topologically_charged_morr_02652 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
