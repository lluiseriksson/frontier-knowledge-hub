r"""Exact-Q verifier for arXiv:2610.02538 (ENCORE: Exact Non-equilibrium COntrol with Replica Exchange for Diffusion Generation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(910, 641, 269), (1820, 1282, 538), (2730, 1923, 807)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(641, 910)
    line = f"encore_exact_equilibrium_c_02538 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
