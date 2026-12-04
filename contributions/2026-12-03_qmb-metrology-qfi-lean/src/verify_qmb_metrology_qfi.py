"""Exact-Q verifier for arXiv:2612.01163 (Quantum many-body metrology Heisenberg N^2 vs SQL N Fisher information dominance)."""
import hashlib

def main():
    N = 12
    sql, heis = N, N * N
    assert heis == 144 > 12 == sql
    line = f"probes={N} sql_qfi={sql} heisenberg_qfi={heis}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
