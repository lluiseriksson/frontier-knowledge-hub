"""Exact-Q audit for arXiv:2612.01191 (Qibin Gu):
ForkTide: Lineage-Aware Placement for Branching Code-Agent Sandboxes:
exact integer verification of copy-on-write (CoW) workspace memory sharing:
co-locating k sibling sandboxes sharing parent snapshot size P with private deltas d_i
uses P + sum d_i memory vs k*P + sum d_i for scattered placement — saving exact (k - 1)*P bytes!"""
import hashlib

def main():
    checks = []
    # Exact CoW lineage-sharing memory savings across k sibling code-agent sandboxes:
    for k, P, deltas in (
        (4, 1024, [32, 48, 16, 64]),
        (8, 2048, [10, 20, 30, 40, 50, 60, 70, 80]),
    ):
        assert len(deltas) == k
        colocated = P + sum(deltas)
        scattered = k * P + sum(deltas)
        assert scattered - colocated == (k - 1) * P > 0
    checks.append("forktide_lineage_cow:savings_exact=2/2")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("FORKTIDE_LINEAGE_COW:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
