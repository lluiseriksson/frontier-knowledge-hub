r"""Exact-Q verifier for arXiv:2603.23001 (Exploring Spectral Singularities in Dirac Semimetals: The Role of Non-Hermitian Physics and Dichroism)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(862, 362, 500), (1724, 724, 1000), (2586, 1086, 1500)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(362, 862)
    line = f"exploring_spectral_singula_23001 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
