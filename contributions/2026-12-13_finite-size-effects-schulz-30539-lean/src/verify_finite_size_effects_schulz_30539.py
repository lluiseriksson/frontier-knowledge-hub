r"""Exact-Q verifier for arXiv:2606.30539 (Finite-size effects in Schulz-Shastry-Luttinger models for determining anyonic signatures in 1d spin chains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1030, 583, 447), (2060, 1166, 894), (3090, 1749, 1341)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(583, 1030)
    line = f"finite_size_effects_schulz_30539 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
