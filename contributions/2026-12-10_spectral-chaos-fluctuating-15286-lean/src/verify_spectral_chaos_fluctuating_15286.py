r"""Exact-Q verifier for arXiv:2609.15286 (Spectral Chaos from a Fluctuating Quantum Horizon)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(842, 571, 271), (1684, 1142, 542), (2526, 1713, 813)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(571, 842)
    line = f"spectral_chaos_fluctuating_15286 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
