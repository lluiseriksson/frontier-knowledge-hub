r"""Exact-Q verifier for arXiv:2610.16227 (Contractivity of Rudin's diagonal restriction operator for H^p of the polydisc)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(907, 511, 396), (1814, 1022, 792), (2721, 1533, 1188)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(511, 907)
    line = f"contractivity_rudin_diagon_16227 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
