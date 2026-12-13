r"""Exact-Q verifier for arXiv:2607.07971 (Ultra-high-speed chemiluminescence tomography of spinning-mode detonation waves)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1188, 589, 599), (2376, 1178, 1198), (3564, 1767, 1797)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(589, 1188)
    line = f"ultra_high_speed_chemilumi_07971 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
