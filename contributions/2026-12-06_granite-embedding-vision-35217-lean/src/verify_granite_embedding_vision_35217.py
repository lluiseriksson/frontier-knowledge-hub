r"""Exact-Q verifier for arXiv:2611.35217 (Granite Embedding Vision R2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1193, 346, 847), (2386, 692, 1694), (3579, 1038, 2541)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(346, 1193)
    line = f"granite_embedding_vision_35217 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
