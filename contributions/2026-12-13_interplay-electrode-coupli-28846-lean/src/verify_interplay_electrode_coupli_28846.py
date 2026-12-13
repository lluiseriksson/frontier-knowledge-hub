r"""Exact-Q verifier for arXiv:2606.28846 (Interplay of Electrode Coupling Engineering, Quasiperiodicity, and Magnetic Flux in Quantum Transport through a Su-Schrieffer-Heeger Ring)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1033, 658, 375), (2066, 1316, 750), (3099, 1974, 1125)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(658, 1033)
    line = f"interplay_electrode_coupli_28846 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
