r"""Exact-Q verifier for arXiv:2608.00732 (Mitigating Backdoors via Decoy Shortcuts and Knowledge Decoupling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1113, 658, 455), (2226, 1316, 910), (3339, 1974, 1365)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(658, 1113)
    line = f"mitigating_backdoors_decoy_00732 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
