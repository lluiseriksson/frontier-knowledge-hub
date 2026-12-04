"""Exact-Q verifier for arXiv:2612.01852 (MQTO star-connector ontology vs all-pairs silos)."""
import hashlib

def main():
    lines = []
    for k in [4, 6, 10, 20]:
        pairwise = k * (k - 1) // 2
        assert k < pairwise
        lines.append(f"K={k}:star={k} pair={pairwise}")
    payload = "|".join(lines)
    print(payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
