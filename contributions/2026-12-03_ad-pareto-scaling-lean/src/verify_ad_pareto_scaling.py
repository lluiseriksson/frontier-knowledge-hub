#!/usr/bin/env python3
"""Exact-Q verifier for arXiv:2612.00834 (Value-aware ad ranking model scaling)."""
import hashlib
from fractions import Fraction

def main() -> None:
    p_head, v_head = Fraction(1, 5), Fraction(4, 5)
    p_tail, v_tail = Fraction(4, 5), Fraction(1, 5)
    dens_head = v_head / p_head
    dens_tail = v_tail / p_tail
    assert dens_head / dens_tail == Fraction(16, 1)
    lines = []
    for m in [2, 4, 8, 16]:
        avg_sel = p_head * m + p_tail * 1
        assert avg_sel == Fraction(m + 4, 5)
        assert avg_sel < m
        lines.append(f"M={m}: uniform={m} selective={avg_sel} saved={Fraction(m - avg_sel, m)}")
    digest = hashlib.sha256("\n".join(lines).encode()).hexdigest()[:16]
    print("\n".join(lines))
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
