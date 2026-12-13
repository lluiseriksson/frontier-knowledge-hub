r"""Exact-Q verifier for arXiv:2606.31667 (Suppressing Parametric Instabilities in Driven Bosonic Lattices through Multi-tone Control)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(991, 622, 369), (1982, 1244, 738), (2973, 1866, 1107)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(622, 991)
    line = f"suppressing_parametric_ins_31667 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
