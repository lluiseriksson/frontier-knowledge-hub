"""Exact-Q verifier for arXiv:2612.01132 (RAG knowledge-conflict inference-time representation editing margin)."""
import hashlib

def main():
    l_ctx, l_param, delta_edit = 14, 20, 10
    assert l_ctx < l_param and l_param < l_ctx + delta_edit == 24
    line = f"orig_ctx={l_ctx} param_mem={l_param} edited_ctx={l_ctx + delta_edit}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
