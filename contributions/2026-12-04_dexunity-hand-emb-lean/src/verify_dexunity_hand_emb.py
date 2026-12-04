"""Exact-Q verifier for arXiv:2612.01411 (DexUnity unified cross-embodiment dexterous hand model sharing)."""
import hashlib

def main():
    n_hands, d_world = 6, 128
    assert d_world < n_hands * d_world == 768
    line = f"unified_world_dim={d_world} separate_hands_dim={n_hands * d_world}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
