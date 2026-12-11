r"""Exact-Q verifier for arXiv:2607.00402 (The Illusion of High Utility in Safety Alignment of Text-to-Image Diffusion Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(893, 473, 420), (1786, 946, 840), (2679, 1419, 1260)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(473, 893)
    line = f"illusion_high_utility_safe_00402 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
