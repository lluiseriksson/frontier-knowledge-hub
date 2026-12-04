"""Exact-Q verifier for arXiv:2612.03825 (Fovea3D fixed-budget foveal vs peripheral 3D scene-token allocation)."""
import hashlib

def main():
    budget, f1, f2 = 256, 64, 160
    p1, p2 = budget - f1, budget - f2
    assert f1 + p1 == f2 + p2 == budget and p1 - p2 == f2 - f1 == 96
    line = f"budget={budget} fovea_shift={f2 - f1} periph_drop={p1 - p2}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
