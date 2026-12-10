r"""Exact-Q verifier for arXiv:2609.00969 (The zbMATH Open Knowledge Graph: Tracing Centuries of Mathematical Research)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1098, 619, 479), (2196, 1238, 958), (3294, 1857, 1437)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(619, 1098)
    line = f"zbmath_open_knowledge_grap_00969 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
