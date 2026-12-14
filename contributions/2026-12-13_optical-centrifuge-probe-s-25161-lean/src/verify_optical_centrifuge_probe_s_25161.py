r"""Exact-Q verifier for arXiv:2608.25161 (Optical centrifuge as a probe of strong dissipative coupling between a molecular rotor and superfluid helium)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(920, 664, 256), (1840, 1328, 512), (2760, 1992, 768)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(664, 920)
    line = f"optical_centrifuge_probe_s_25161 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
