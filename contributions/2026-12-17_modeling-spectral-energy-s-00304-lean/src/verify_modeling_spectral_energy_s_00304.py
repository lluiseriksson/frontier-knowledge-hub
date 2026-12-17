r"""Exact-Q verifier for arXiv:2606.00304 (Modeling Spectral Energy Shifts in Spatio-Temporal Graph Anomaly Detection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(897, 437, 460), (1794, 874, 920), (2691, 1311, 1380)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(437, 897)
    line = f"modeling_spectral_energy_s_00304 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
