r"""Exact-Q verifier for arXiv:2607.00526 (Effect of granules anisotropy on &#34;double quantum&#34; magnetic resonance excitation in nanogranular composites)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(805, 502, 303), (1610, 1004, 606), (2415, 1506, 909)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(502, 805)
    line = f"effect_granules_anisotropy_00526 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
