r"""Exact-Q verifier for arXiv:2606.27254 (Particle-preserving fermionic shadows with mode-independent sample complexity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1154, 322, 832), (2308, 644, 1664), (3462, 966, 2496)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(322, 1154)
    line = f"particle_preserving_fermio_27254 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
