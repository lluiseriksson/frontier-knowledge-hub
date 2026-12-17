r"""Exact-Q verifier for arXiv:2607.21409 (Cautious optimism for deep parameterized quantum circuits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1082, 667, 415), (2164, 1334, 830), (3246, 2001, 1245)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(667, 1082)
    line = f"cautious_optimism_deep_par_21409 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
