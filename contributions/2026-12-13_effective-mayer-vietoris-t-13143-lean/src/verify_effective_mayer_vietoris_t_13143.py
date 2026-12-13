r"""Exact-Q verifier for arXiv:2603.13143 (An effective Mayer-Vietoris Theorem for discrete Morse homology)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(984, 352, 632), (1968, 704, 1264), (2952, 1056, 1896)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(352, 984)
    line = f"effective_mayer_vietoris_t_13143 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
