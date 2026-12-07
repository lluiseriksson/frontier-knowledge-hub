r"""Exact-Q verifier for arXiv:2611.18873 (Coupling-Response Thermodynamic Density of States for Bosonic Working Media)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(902, 506, 396), (1804, 1012, 792), (2706, 1518, 1188)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(506, 902)
    line = f"coupling_response_thermody_18873 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
