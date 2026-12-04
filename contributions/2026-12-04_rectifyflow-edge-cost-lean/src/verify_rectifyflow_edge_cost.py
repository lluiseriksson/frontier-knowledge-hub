"""Exact-Q verifier for arXiv:2612.01860 (RectifyFlow selective edge-cloud rectification cost savings)."""
import hashlib

def main():
    n_edge, n_cloud, c_edge, c_cloud = 16, 4, 1, 10
    cost_rectify = n_edge * c_edge + n_cloud * c_cloud
    cost_all_cloud = (n_edge + n_cloud) * c_cloud
    assert cost_rectify == 56 < 200 == cost_all_cloud
    line = f"rectify_cost={cost_rectify} all_cloud_cost={cost_all_cloud} saved={cost_all_cloud - cost_rectify}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
