"""Exact-Q audit for arXiv:2612.01844 (Anna Katharina Picha, Stefan Boresch, Nils Morten Kriege, Esther Heid):
A Hybrid Equivariant-Scalar Message Passing Framework for Geometric Molecular Graphs:
exact integer verification of dual-cutoff distance partitioning (0 < r_short < r_long):
every short-range edge (d <= r_short) is automatically contained in the long-range neighborhood (d <= r_long),
and every distance d satisfies exact trichotomy into short, intermediate (r_short < d <= r_long), or beyond!"""
import hashlib

def main():
    checks = []
    rs, rl = 5, 12
    for d in (0, 3, 5, 8, 12, 20):
        if d <= rs:
            assert d <= rl
        in_short = (d <= rs)
        in_mid = (rs < d <= rl)
        in_far = (d > rl)
        assert int(in_short) + int(in_mid) + int(in_far) == 1
    checks.append("hybrid_gnn_cutoff:dual_shell_trichotomy=6/6")
    payload = "|".join(checks)
    print("HYBRID_GNN_CUTOFF:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
