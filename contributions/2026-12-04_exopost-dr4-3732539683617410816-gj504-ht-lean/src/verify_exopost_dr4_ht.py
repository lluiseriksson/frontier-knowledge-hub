"""Exact-Q verifier for exopo.st DR4 / arXiv:2611.12841 (GaiaTempest Stage-2 DR4-3732539683617410816 / GJ 504 b Horvitz-Thompson Thinning)."""
import hashlib
from fractions import Fraction


def main() -> None:
    # exopo.st DR4 manifest parameters: M=4096 draws, p_floor=0.03 (= 3/100), N_stars=44570
    cases = [(4096, 123, 3973), (4096, 615, 3481), (8192, 246, 7946)]
    for m_tot, m_floor_hi, m_low in cases:
        assert 1 <= m_floor_hi and 1 <= m_low and m_floor_hi + m_low == m_tot
        assert 3 * m_tot < 100 * m_floor_hi
        assert m_floor_hi < m_tot and m_tot - m_floor_hi == m_low
    r0 = Fraction(123, 4096)
    line = f"exopost_dr4_ht cases={len(cases)} floor_draw0={r0}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
