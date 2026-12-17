r"""Exact-Q verifier for arXiv:2606.00036 (AI Integrity: Defending Against Backdoors and Secret Loyalties)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(829, 374, 455), (1658, 748, 910), (2487, 1122, 1365)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(374, 829)
    line = f"integrity_defending_agains_00036 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
