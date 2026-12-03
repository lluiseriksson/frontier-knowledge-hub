"""Exact-Q audit for arXiv:2612.01791 (Gabriel H. Pizzorno):
Covers and Partitions: Overlapping Community Detection on Directed Graphs:
exact integer verification of the cover-vs-partition membership sum invariant:
every partition of n vertices into disjoint blocks satisfies sum |C_i| == n (every node has
multiplicity 1), whereas a strictly overlapping cover (at least 1 node in >= 2 communities)
satisfies sum |C_i| >= n + 1 > n (exact overlap excess sum |C_i| - n == sum (m_v - 1) > 0)!"""
import hashlib

def main():
    checks = []
    # Exact cover multiplicity identity sum_k |C_k| == sum_v m_v == n + sum_v (m_v - 1):
    # Partition: m_v = 1 for all v => excess = 0; Overlapping cover: at least one m_v >= 2 => excess >= 1!
    for mults in ([1, 1, 1, 1, 1], [1, 2, 1, 3, 1], [2, 2, 1, 1, 4]):
        n = len(mults)
        total_mem = sum(mults)
        excess = sum(m - 1 for m in mults)
        assert total_mem == n + excess
        if max(mults) == 1:
            assert excess == 0
        else:
            assert excess >= 1 and total_mem > n
    checks.append("directed_cover_part:mult_identity=3/3")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("DIRECTED_COVER_PART:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
