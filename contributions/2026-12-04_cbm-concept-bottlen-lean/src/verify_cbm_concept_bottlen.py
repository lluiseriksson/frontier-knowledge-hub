"""Exact-Q verifier for arXiv:2612.01077 (Concept Bottleneck Model intermediate concept-layer compression)."""
import hashlib

def main():
    d_in, k_concepts, d_out = 512, 32, 10
    p_cbm = d_in * k_concepts + k_concepts * d_out
    assert p_cbm == k_concepts * (d_in + d_out) == 16704
    line = f"cbm_weights={p_cbm} concept_dim={k_concepts}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
