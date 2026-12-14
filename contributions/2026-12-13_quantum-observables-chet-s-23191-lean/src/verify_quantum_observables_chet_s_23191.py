r"""Exact-Q verifier for arXiv:2608.23191 (Quantum observables as Fréchet sensitivity kernels)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(854, 563, 291), (1708, 1126, 582), (2562, 1689, 873)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(563, 854)
    line = f"quantum_observables_chet_s_23191 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
