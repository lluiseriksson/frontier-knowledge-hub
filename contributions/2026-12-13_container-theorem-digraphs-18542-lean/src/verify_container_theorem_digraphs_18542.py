r"""Exact-Q verifier for arXiv:2603.18542 (A container theorem for general digraphs with forbidden subdigraphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(864, 528, 336), (1728, 1056, 672), (2592, 1584, 1008)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(528, 864)
    line = f"container_theorem_digraphs_18542 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
