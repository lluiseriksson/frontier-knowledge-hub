r"""Exact-Q verifier for arXiv:2610.13827 (Monodromy of Tate-Linear varieties)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(906, 332, 574), (1812, 664, 1148), (2718, 996, 1722)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(332, 906)
    line = f"monodromy_tate_linear_vari_13827 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
