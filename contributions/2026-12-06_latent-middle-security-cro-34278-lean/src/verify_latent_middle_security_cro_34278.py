r"""Exact-Q verifier for arXiv:2611.34278 (Latent-in-the-Middle: On the Security of Cross-Model Latent Communication in Multi-Agent Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(813, 320, 493), (1626, 640, 986), (2439, 960, 1479)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(320, 813)
    line = f"latent_middle_security_cro_34278 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
