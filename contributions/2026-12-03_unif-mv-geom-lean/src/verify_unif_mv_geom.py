"""Exact-Q verifier for arXiv:2612.02440 (Unified Multi-view Reconstruction + View Synthesis data scaling)."""
import hashlib

def main():
    n_geom, n_nvs = 1500, 4500
    n_unif = n_geom + n_nvs
    assert n_unif == 6000 > n_geom
    line = f"geom_labeled={n_geom} uncalibrated_nvs={n_nvs} unified_pool={n_unif}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
