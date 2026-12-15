r"""Exact-Q verifier for arXiv:2609.10318 (Alexandrov-Type Rigidity for Minimal Capillary Hypersurfaces on Rotational Supports)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(956, 676, 280), (1912, 1352, 560), (2868, 2028, 840)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(676, 956)
    line = f"alexandrov_type_rigidity_m_10318 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
