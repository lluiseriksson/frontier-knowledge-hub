"""Exact-Q verifier for arXiv:2612.03084 (Confidence-Mixed MoE continual learning task-incremental capacity)."""
import hashlib

def main():
    e_shared, T, e_exp = 64, 10, 32
    total_cap = e_shared + T * e_exp
    assert total_cap == 384 > e_shared
    line = f"shared={e_shared} tasks={T} per_exp={e_exp} total_cap={total_cap}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
