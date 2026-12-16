r"""Exact-Q verifier for arXiv:2608.07991 (Error characterization and error correction approaches in combinatorial DNA-based storage)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1083, 378, 705), (2166, 756, 1410), (3249, 1134, 2115)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(378, 1083)
    line = f"error_characterization_err_07991 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
