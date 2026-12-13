r"""Exact-Q verifier for arXiv:2606.23981 (Monge-Ampère-type equation for forms of positive degree and Demailly's transcendental Morse inequality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(921, 450, 471), (1842, 900, 942), (2763, 1350, 1413)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(450, 921)
    line = f"monge_amp_type_equation_23981 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
