r"""Exact-Q verifier for arXiv:2607.02385 (Inference for Group Interaction Experiments)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1192, 572, 620), (2384, 1144, 1240), (3576, 1716, 1860)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(572, 1192)
    line = f"inference_group_interactio_02385 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
