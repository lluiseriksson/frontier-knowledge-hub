"""Exact-Q audit for arXiv:2612.01355 (Hidekazu Anno):
Betweenness-based comparability and dictatorship: Two-agent case:
exact finite-combinatorial verification of Grandmont (1978) betweenness on the 6 strict linear orders
of 3 alternatives {0, 1, 2}:
1. Reflexive unanimity: B(P, P) == {P} for all 6 rankings P in S_3;
2. Symmetry: B(P1, P2) == B(P2, P1) for all 36 pairs;
3. For any two adjacent rankings (Kendall-tau distance 1), B(P1, P2) == {P1, P2} (ONLY the two agents'
   own rankings lie between them -> no non-dictatorial compromise exists at distance 1!)"""
from itertools import permutations
import hashlib

def pairs(ranking):
    # Set of ordered pairs (x, y) where x is strictly preferred to y
    return {(ranking[i], ranking[j]) for i in range(3) for j in range(i + 1, 3)}

def main():
    checks = []
    orders = list(permutations((0, 1, 2)))
    assert len(orders) == 6
    psets = [pairs(o) for o in orders]
    # Grandmont betweenness: Q is between P1 and P2 iff (P1 cap P2) subseteq Q subseteq (P1 cup P2)!
    def between(p1, p2):
        inter = p1 & p2
        union = p1 | p2
        return [idx for idx, q in enumerate(psets) if inter <= q <= union]
    # Check unanimity B(P, P) == {P} and symmetry B(P1, P2) == B(P2, P1):
    adj_count = 0
    for i in range(6):
        assert between(psets[i], psets[i]) == [i]
        for j in range(6):
            bij = between(psets[i], psets[j])
            assert bij == between(psets[j], psets[i])
            # Kendall-tau distance = number of inverted pairs:
            dist = len(psets[i] - psets[j])
            if dist == 1:
                assert set(bij) == {i, j}  # NO compromise ranking exists between adjacent rankings!
                adj_count += 1
    assert adj_count == 12  # 6-cycle hexagon of S_3 permutohedron has 6*2 = 12 directed edges!
    checks.append("grandmont_2agent:unanimity=6/6,symm=36/36,adj_no_comp=12/12")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("GRANDMONT_2AGENT:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
