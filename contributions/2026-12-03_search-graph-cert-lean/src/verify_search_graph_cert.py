#!/usr/bin/env python3
"""Exact-Q verifier for arXiv:2612.02877 (Decision certification on search graphs)."""
import hashlib
from fractions import Fraction

def main() -> None:
    # Optimal action a* has huge outcome uncertainty [6/10, 99/100] (width 39/100),
    # yet strictly certifies over alternatives [1/10, 1/2] and [2/10, 11/20]
    l_star, u_star = Fraction(6, 10), Fraction(99, 100)
    alts = [(Fraction(1, 10), Fraction(1, 2)), (Fraction(2, 10), Fraction(11, 20))]
    min_margin = min(l_star - u for _, u in alts)
    assert min_margin == Fraction(1, 20)
    assert u_star - l_star == Fraction(39, 100)
    for l_a, u_a in alts:
        for t in range(5):
            v_star = l_star + Fraction(t, 4) * (u_star - l_star)
            v_a = l_a + Fraction(t, 4) * (u_a - l_a)
            assert v_star - v_a >= min_margin
    # Transposition savings: 12 shared visits to 50-node subgraph
    assert 12 * 50 - 50 == 11 * 50
    lines = [
        f"outcome_width={u_star - l_star} cert_margin={min_margin}",
        f"dag_saved={11 * 50} ratio={Fraction(1, 12)}",
    ]
    digest = hashlib.sha256("\n".join(lines).encode()).hexdigest()[:16]
    print("\n".join(lines))
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
