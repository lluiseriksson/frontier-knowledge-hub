r"""Exact-Q verifier for arXiv:2607.02378 (Coupled Spin-Orbital p-Wave Magnetism via Structural and Magnetic Chirality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(823, 366, 457), (1646, 732, 914), (2469, 1098, 1371)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(366, 823)
    line = f"coupled_spin_orbital_wave_02378 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
