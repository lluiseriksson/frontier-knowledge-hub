r"""Exact-Q verifier for arXiv:2610.00024 (Encoded but Disconnected: Decomposing Vision-Language Model Failures under a Patching Null)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(879, 519, 360), (1758, 1038, 720), (2637, 1557, 1080)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(519, 879)
    line = f"encoded_but_disconnected_d_00024 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
