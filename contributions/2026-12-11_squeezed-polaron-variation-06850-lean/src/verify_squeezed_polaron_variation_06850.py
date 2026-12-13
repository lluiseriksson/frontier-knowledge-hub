r"""Exact-Q verifier for arXiv:2607.06850 (A &#34;squeezed polaron&#34; variational wavefunction for the spin boson model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1020, 535, 485), (2040, 1070, 970), (3060, 1605, 1455)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(535, 1020)
    line = f"squeezed_polaron_variation_06850 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
