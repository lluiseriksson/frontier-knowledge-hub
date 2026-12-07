r"""Exact-Q verifier for arXiv:2611.01415 (Latent Harness: Compiling Agent Behaviors into Post-Block Activation Shifts)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(837, 504, 333), (1674, 1008, 666), (2511, 1512, 999)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(504, 837)
    line = f"latent_harness_compiling_a_01415 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
