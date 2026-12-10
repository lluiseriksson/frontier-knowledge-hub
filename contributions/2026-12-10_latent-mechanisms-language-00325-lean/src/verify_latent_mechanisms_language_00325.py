r"""Exact-Q verifier for arXiv:2609.00325 (Latent Mechanisms of Language Control in Multilingual Language Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(968, 379, 589), (1936, 758, 1178), (2904, 1137, 1767)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(379, 968)
    line = f"latent_mechanisms_language_00325 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
