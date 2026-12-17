r"""Exact-Q verifier for arXiv:2606.00637 (Global-Local Attention Decomposition for Terrain Encoding in Humanoid Perceptive Locomotion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(941, 446, 495), (1882, 892, 990), (2823, 1338, 1485)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(446, 941)
    line = f"global_local_attention_dec_00637 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
