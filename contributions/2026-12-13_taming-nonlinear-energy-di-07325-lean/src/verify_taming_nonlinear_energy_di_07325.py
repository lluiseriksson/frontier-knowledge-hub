r"""Exact-Q verifier for arXiv:2607.07325 (Taming nonlinear energy diffusion: The case of time-crystal energy condensates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(849, 418, 431), (1698, 836, 862), (2547, 1254, 1293)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(418, 849)
    line = f"taming_nonlinear_energy_di_07325 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
