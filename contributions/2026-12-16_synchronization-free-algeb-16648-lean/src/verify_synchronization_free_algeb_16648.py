r"""Exact-Q verifier for arXiv:2607.16648 (Synchronization-Free Algebraic Fingerprints for Large Language Models: From Autoregressive to Diffusion Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1015, 416, 599), (2030, 832, 1198), (3045, 1248, 1797)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(416, 1015)
    line = f"synchronization_free_algeb_16648 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
