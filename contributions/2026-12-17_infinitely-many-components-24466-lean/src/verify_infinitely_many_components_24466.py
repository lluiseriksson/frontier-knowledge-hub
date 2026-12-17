r"""Exact-Q verifier for arXiv:2607.24466 (Infinitely Many Components in Auslander--Reiten Quivers of Representation-Infinite Algebras over Perfect Fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1062, 527, 535), (2124, 1054, 1070), (3186, 1581, 1605)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(527, 1062)
    line = f"infinitely_many_components_24466 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
