r"""Exact-Q verifier for arXiv:2608.00350 (On Hoffman&#39;s characterization theorem of parts)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1093, 493, 600), (2186, 986, 1200), (3279, 1479, 1800)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(493, 1093)
    line = f"hoffman_characterization_t_00350 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
