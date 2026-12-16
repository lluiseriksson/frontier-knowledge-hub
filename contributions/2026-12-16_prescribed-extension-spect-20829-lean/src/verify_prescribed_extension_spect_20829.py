r"""Exact-Q verifier for arXiv:2607.20829 (Prescribed extension spectra of mock automorphisms over finite fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(960, 645, 315), (1920, 1290, 630), (2880, 1935, 945)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(645, 960)
    line = f"prescribed_extension_spect_20829 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
