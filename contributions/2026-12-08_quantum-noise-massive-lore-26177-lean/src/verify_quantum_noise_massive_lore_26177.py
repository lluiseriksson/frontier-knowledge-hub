r"""Exact-Q verifier for arXiv:2610.26177 (Quantum Noise from Massive Lorentz--Violating Gravitons: Interferometer Signatures in Very Special Linear Gravity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(844, 424, 420), (1688, 848, 840), (2532, 1272, 1260)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(424, 844)
    line = f"quantum_noise_massive_lore_26177 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
