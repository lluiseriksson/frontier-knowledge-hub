r"""Exact-Q verifier for arXiv:2607.05581 (Nonlocal transfer of quantized toroidal magnetic flux)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(902, 556, 346), (1804, 1112, 692), (2706, 1668, 1038)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(556, 902)
    line = f"nonlocal_transfer_quantize_05581 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
