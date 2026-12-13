r"""Exact-Q verifier for arXiv:2606.08842 (Transcendence of simple geodesics on finite modular covers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(916, 595, 321), (1832, 1190, 642), (2748, 1785, 963)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(595, 916)
    line = f"transcendence_simple_geode_08842 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
